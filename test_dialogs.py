"""Run standalone with PyQt6 or PyQt5. Uses synthetic data, no account or network."""
import os, sys, json, io
from concurrent.futures import Future
from types import SimpleNamespace as NS
from unittest.mock import Mock, patch
os.environ["QT_QPA_PLATFORM"] = "offscreen"
try:
    from PyQt6 import QtWidgets as qt, QtGui
    qt.QAction = QtGui.QAction
    from PyQt6.QtCore import QT_VERSION_STR
except ImportError:
    from PyQt5 import QtWidgets as qt
    from PyQt5.QtCore import QT_VERSION_STR

app = qt.QApplication([])
mw = qt.QMainWindow()
messages = []
cfg = {}
mw.addonManager = NS(getConfig=lambda _:cfg,writeConfig=lambda name,data:cfg.update(data))
mw.form = NS(menuTools=qt.QMenu(mw))
mw.reset = Mock()
mw.pm=NS(profileFolder=lambda:"/synthetic/first")
class Note(dict):
    id,mid=1,2
    def fields_check(self): return 0
col=mw.col=Mock()
col.decks.current.return_value={"id":42}
col.decks.all_names_and_ids.return_value=[NS(name="Scratch",id=42)]
col.models.by_name.return_value={"flds":[{"name":"Front"},{"name":"Back"}],"tmpls":[{}]}
col.new_note.side_effect=lambda _:Note()
pending=[]
mw.taskman=NS(run_in_background=lambda task,done:pending.append((task,done)))
sys.modules.update({"aqt":NS(mw=mw,gui_hooks=NS(profile_will_close=[])),
                    "aqt.qt":qt,"aqt.utils":NS(showInfo=messages.append),
                    "anki.collection":NS(AddNoteRequest=NS)})
import addon
from addon import plan,core
card=dict(front="Why do we need ports?",essence="A port selects a service.",
          walkthrough="Two services share one IP.\n\nOne listens on 8080.",pattern="endpoint",
          evidence="",solution="",check="",followup="",answer="")
edit=dict(approach="Show two services",replacement="The API uses 8080 & the database uses 5432.",check="Which port reaches the API?")
sent=[]
def transport(req,timeout):
    if req.full_url==plan.API+"/models":
        return io.BytesIO(json.dumps(dict(models=[dict(display_name="Astra",slug=core.ASTRA,visibility="list")])).encode())
    assert req.full_url==plan.API+"/responses" and req.get_method()=="POST"
    assert req.get_header("Authorization")=="Bearer synthetic"
    assert req.get_header("Accept")=="text/event-stream"
    assert req.data.decode()==previewed[-1]
    body=json.loads(req.data)
    assert body["model"]=="gpt-6.3-astra" and body["reasoning"]=={"effort":"low"}
    sent.append(json.loads(body["input"][0]["content"]))
    if scenario=="interrupted":return io.BytesIO(b'data: {"type":"response.incomplete"}\n')
    payload=json.dumps({"candidates":[edit]} if revision else {"cards":[card]})
    events=[dict(type="response.output_text.delta",delta=payload[:15]),
            dict(type="response.output_text.delta",delta=payload[15:]),dict(type="response.completed")]
    return io.BytesIO(b''.join(b'data: '+json.dumps(x).encode()+b'\n\n' for x in events))

def click(d,title):
    next(w for w in d.findChildren(qt.QPushButton) if w.text().startswith(title)).click()
previewed=[]
def drive(d):
    if d.windowTitle().startswith("Review outgoing"):
        previewed.append(d.findChild(qt.QPlainTextEdit).toPlainText())
        if scenario=="cancel":return 0
        click(d,"Send once")
        return 1
    boxes=d.findChildren(qt.QComboBox)
    areas=d.findChildren(qt.QPlainTextEdit)
    prompt=next(x for x in areas if not x.isReadOnly())
    progress=d.findChild(qt.QProgressBar)
    if revision:
        if scenario=="economy":boxes[0].setCurrentIndex(0)
        cursor=areas[0].document().find("One listens on 8080.")
        assert not cursor.isNull()
        areas[0].setTextCursor(cursor)
        prompt.setPlainText("Name both services.")
    else:
        if scenario=="generate":
            click(d,"Learning profile")
            click(d,"Learning profile")
        boxes[2].setCurrentIndex(0)
        prompt.setPlainText("Teach a beginner why ports exist.")
    apply=next(w for w in d.findChildren(qt.QPushButton) if w.text().startswith(("Add previewed","Confirm selected")))
    assert not apply.isEnabled()
    click(d,"Preview exact")
    if scenario=="cancel":
        assert not pending and not apply.isEnabled()
        return
    assert progress.isVisible() and progress.maximum()==0 and len(pending)==1
    task,done=pending.pop()
    f=Future()
    try:f.set_result(task())
    except Exception as exc:f.set_exception(exc)
    done(f)
    assert not progress.isVisible()
    if scenario=="interrupted":
        assert not apply.isEnabled() and "No changes" in areas[-1].toPlainText()
        return
    assert apply.isEnabled(),areas[-1].toPlainText()
    if revision:
        assert sent[-1]["selected"]=="One listens on 8080."
        assert ("note" in sent[-1])==(scenario!="economy")
        if scenario=="stale":note["Front"]="Concurrent change"
    else:
        assert sent[-1]["learner"]==dict(subject="Networking",familiarity="New to DNS",objective="Diagnose and troubleshoot")
        assert sent[-2].get("learner") is None
        assert sent[-1]["count"]==1 and sent[-1]["request"]==prompt.toPlainText()
    apply.click()

actions=iter(["save","override","reuse","other","delete"])
def dialog_exec(d):
    if d.windowTitle()=="Learning profile":
        step=next(actions)
        saved,level,outcome=d.findChildren(qt.QComboBox)
        if step=="save":
            d.findChildren(qt.QLineEdit)[0].setText("Networking")
            level.setCurrentIndex(3)
            outcome.setCurrentIndex(5)
            click(d,"Save and use")
        elif step=="override":
            level.setCurrentText("New to DNS")
            click(d,"Use for this draft")
        elif step=="other":
            assert saved.count()==1
        else:
            saved.setCurrentIndex(1)
            assert level.currentText()==addon.learner.LEVELS[3]
            click(d,"Delete saved" if step=="delete" else "Use for this draft")
        return 1
    d.show()
    app.processEvents()
    try:return drive(d)
    finally:d.close()
with patch.object(plan.net,"build_opener",return_value=NS(open=transport)),patch.object(qt.QDialog,"exec",dialog_exec),patch.object(qt.QMessageBox,"question",return_value=qt.QMessageBox.StandardButton.Yes):
    addon.session=plan.Session(dict(label="Synthetic",client="test-id"),dict(access_token="synthetic"),{})
    for scenario in ["cancel","interrupted","generate","stale","economy","balanced"]:
        revision=scenario in ("stale","economy","balanced")
        if revision:
            note=Note(original)
            mw.state="review"
            mw.reviewer=NS(card=NS(note=lambda:note))
            col.get_note.return_value=note
            cfg["profiles"]["test-id"]="balanced"
            col.update_note.reset_mock()
        addon.run("revise" if revision else "generate")
        if scenario=="generate":
            col.add_notes.assert_called_once()
            req=col.add_notes.call_args.args[0][0]
            assert req.deck_id==42 and req.note.tags==["pattern::endpoint"]
            original=dict(req.note)
            assert "Worked walkthrough" in original["Back"]
        elif scenario=="stale":
            col.update_note.assert_not_called()
            assert note["Back"]==original["Back"] and "Note changed" in messages[-1]
        elif revision:
            col.update_note.assert_called_once()
            assert note["Front"]==original["Front"]
            assert note["Back"]==original["Back"].replace("One listens on 8080.","The API uses 8080 &amp; the database uses 5432.")
        else:
            col.add_notes.assert_not_called()
        print("PASS",scenario)
    current={}
    addon.learner.edit(mw,mw,current)
    assert current["subject"]=="Networking"
    mw.pm.profileFolder=lambda:"/synthetic/second"
    addon.learner.edit(mw,mw,{})
    mw.pm.profileFolder=lambda:"/synthetic/first"
    addon.learner.edit(mw,mw,current)
    assert not current and not any(cfg["learners"].values())
    print("PASS profile persistence, override, isolation and deletion")
assert len(sent)==5
print("Qt",QT_VERSION_STR,"verified 5 synthetic requests and 1 cancelled preview")
