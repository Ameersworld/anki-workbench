from aqt import mw, gui_hooks
from aqt.qt import QApplication,QAction,QDialog,QVBoxLayout,QLabel,QPlainTextEdit,QPushButton,QComboBox,QFileDialog,QMessageBox
from aqt.utils import showInfo
from . import core,plan,teaching
import uuid,html,webbrowser
from pathlib import Path
session=None
busy=False
def account_dialog():
 global busy
 if busy:return showInfo("Account request already in progress.")
 cfg=mw.addonManager.getConfig(__name__) or {}
 if not cfg.get("host"):
  cfg["host"]=uuid.uuid4().urn
  mw.addonManager.writeConfig(__name__,cfg)
 accounts=cfg.setdefault("accounts",[])
 d=QDialog(mw);d.setWindowTitle("Anki Workbench • ChatGPT");d.setMinimumWidth(440)
 layout=QVBoxLayout(d)
 def button(title,action):
  b=QPushButton(title);layout.addWidget(b);b.clicked.connect(action);return b
 info=QLabel("Eligible requests use your ChatGPT plan or available credits.\nGo or limited access? Try Economy or Tools → Workbench • Manual.\nNo API key fallback. Sign in again after restarting Anki.")
 layout.addWidget(info)
 button("Manage usage",usage)
 if session:
  layout.addWidget(QLabel("Using ChatGPT plan • "+account_name(session.account)))
  button("Sign out before switching accounts",lambda:connect(True))
 else:
  choice=QComboBox();layout.addWidget(choice)
  for a in accounts:choice.addItem(account_name(a))
  choice.addItem("Add a ChatGPT account or workspace")
  choice.setCurrentIndex(next((i for i,a in enumerate(accounts) if a['client']==cfg.get('last')),0))
  button("Continue with ChatGPT",lambda:connect(False))
 status=QLabel("");layout.addWidget(status)
 def connect(out):
  global busy,session
  if busy:return
  busy=True;d.setEnabled(False)
  status.setText("Signing out…" if out else "Finish sign-in in your browser within three minutes.")
  if out:task=session.end;session=None
  else:
   index=choice.currentIndex()
   account=accounts[index] if index<len(accounts) else {}
   task=lambda:plan.login(cfg['host'],account)
  def finish(f):
   global busy,session
   busy=False
   d.setEnabled(True);d.accept()
   try:
    result=f.result()
    if out:
     if not result:showInfo("Signed out locally. Revocation unconfirmed. Disconnect in ChatGPT settings.")
     return
    a=result.account
    if not any(old['client']==a['client'] for old in accounts):accounts.append(a)
    first=not cfg.get('welcomed')
    cfg.update(last=a['client'],welcomed=True)
    mw.addonManager.writeConfig(__name__,cfg)
    session=result
    if first:showInfo("You’re using your ChatGPT plan. Eligible requests use included usage or available credits. Select Manage usage to review settings.")
   except Exception as err:showInfo(str(err) if isinstance(err,plan.Problem) else 'Sign-in could not be verified. Check network and account eligibility.')
  mw.taskman.run_in_background(task,finish)
 d.exec()

def usage():
 webbrowser.open('https://chatgpt.com/settings/usage')
def account_name(a):
 return a['label']+' • '+a['client'][-7:]
def run(mode,manual=False):
 if not manual and not session:account_dialog()
 if not manual and not session:return
 active=None if manual else session
 revision=mode=='revise'
 if revision:
  card=getattr(mw.reviewer,'card',None)
  if mw.state!='review' or not card:return showInfo('Open a card in Review first.')
  note=card.note();snapshot=dict(note.items());nid=note.id;col=mw.col
  options=[(name,x) for name,raw in snapshot.items() for x in core.blocks(raw)]
  if not options:return showInfo('No editable text found.')
 d=QDialog(mw);d.resize(760,740);d.setWindowTitle('Anki Workbench • '+mode.title());box=QVBoxLayout(d)
 def add(w):box.addWidget(w);return w
 def label(s):w=add(QLabel(s));w.setWordWrap(True)
 def area(value,readonly=False):
  w=add(QPlainTextEdit());w.setPlainText(value);w.setReadOnly(readonly);return w
 config=mw.addonManager.getConfig(__name__) or {}
 registration="manual" if manual else active.account["client"]
 profilebox=add(QComboBox())
 for key,(title,drafts,limit) in teaching.PROFILES.items():
  profilebox.addItem(f"{title} • "+(f"up to {limit} edits" if revision else f"{drafts} draft(s) by default"),key)
 default=config.get("profiles",{}).get(registration,"economy" if manual else "balanced")
 profilebox.setCurrentIndex(max(0,profilebox.findData(default)))
 if revision:
  label('Choose one text block. Highlight a unique phrase within it, or leave unselected to edit the entire displayed block. All other text is locked. This affects every card using this note field.')
  choose=add(QComboBox())
  for ix,(name,x) in enumerate(options):choose.addItem(f'{ix+1}   {name}   {x[2][:85]}')
  original=area(options[0][1][2],True)
  choose.currentIndexChanged.connect(lambda i:original.setPlainText(options[i][1][2]))
  label('What should change? Economy includes the selected block only. Other profiles include all note fields.')
 else:
  label('Choose a learning goal and number of cards. Automatic works with a topic alone.')
  goal=add(QComboBox())
  for key,title in teaching.GOALS.items():goal.addItem(title,key)
  count=add(QComboBox());count.addItems(['1','2','3','4']);count.setCurrentIndex(2)
 prompt=area('')
 extras=[]
 if not revision:
  prompt.setPlaceholderText('What do you want to learn? Include your level or prior knowledge if useful.')
  for hint in ['Optional source material to learn from', 'Optional example of a card you like']:
   boxfield=area('');boxfield.setPlaceholderText(hint);boxfield.setMaximumHeight(62);extras.append(boxfield)
  extras.append(goal)
 if manual:
  label('Manual mode • Copy the prompt to ChatGPT and paste its JSON reply. No sign-in or network call by this tool.')
 else:
  label('Using ChatGPT plan • '+account_name(active.account))
  add(QPushButton('Manage usage')).clicked.connect(usage)
 modelbox=add(QComboBox())
 if active:
  for name,slug in active.models:modelbox.addItem(name,slug)
 else:modelbox.hide()
 effortbox=add(QComboBox())
 effortbox.addItem("Reasoning • model default",None)
 for level in core.EFFORTS:effortbox.addItem("Reasoning • "+level,level)
 def refresh_effort(*args):
  effortbox.setCurrentIndex(0)
  effortbox.setEnabled(modelbox.currentData()==core.ASTRA)
 modelbox.currentIndexChanged.connect(refresh_effort)
 if manual:effortbox.hide()
 def load_profile(*args):
  profile=profilebox.currentData()
  if not revision:count.setCurrentIndex(teaching.PROFILES[profile][1]-1)
  if manual:return
  saved=config.get('choices',{}).get(registration+'/'+mode+('/'+profile if profile!='balanced' else ''),{})
  selected,initial=core.preference(active.models,mode,saved,profile)
  modelbox.setCurrentIndex(modelbox.findData(selected))
  refresh_effort()
  if initial:effortbox.setCurrentIndex(effortbox.findData(initial))
 load_profile()
 profilebox.currentIndexChanged.connect(load_profile)
 send=add(QPushButton('Copy prompt and paste reply…' if manual else 'Preview exact request…'))
 results=add(QComboBox());preview=area('',True)
 apply=add(QPushButton('Confirm selected edit…' if revision else 'Save this batch as Anki TXT…'));apply.setEnabled(False)
 state={}
 def invalidate(*args):
  results.clear();preview.clear();apply.setEnabled(False);state.clear()
 def display(idx):
  if idx<0:return
  r=state['rows'][idx]
  if revision:
   preview.setPlainText('BEFORE\n'+state['before']+'\n\nAFTER\n'+r['replacement']+'\n\nCHECK\n'+r['check'])
  else:preview.setPlainText('\n\n'.join(k.upper()+'\n'+r[k] for k in core.keys if r[k]))
 results.currentIndexChanged.connect(display)
 profilebox.currentIndexChanged.connect(invalidate)
 effortbox.currentIndexChanged.connect(invalidate)
 prompt.textChanged.connect(invalidate);modelbox.currentIndexChanged.connect(invalidate)
 (choose if revision else count).currentIndexChanged.connect(invalidate)
 if not revision:
  goal.currentIndexChanged.connect(invalidate)
  for field in extras[:2]:field.textChanged.connect(invalidate)
 def request():
  text=prompt.toPlainText().strip()
  if not text:return showInfo('Enter your instructions first.')
  invalidate()
  profile=profilebox.currentData()
  pref_key=registration+'/'+mode+('/'+profile if profile!='balanced' else '')
  context={'request':text}
  if revision:
   name,block=options[choose.currentIndex()];raw=snapshot[name]
   try:i,j=core.span(raw,block,original.textCursor().selectedText().replace('\u2029','\n'))
   except ValueError as err:return showInfo(str(err))
   state.update(name=name,i=i,j=j,before=html.unescape(raw[i:j]))
   context=core.revision_context(text,name,state['before'],block[2],snapshot,profile)
   amount=teaching.PROFILES[profile][2]
  else:
   amount=int(count.currentText())
   context.update(count=amount,goal=goal.currentData(),source=extras[0].toPlainText(),example=extras[1].toPlainText())
  model=modelbox.currentData();effort=effortbox.currentData()
  body=core.payload(mode,model,context,effort,profile)
  def receive(get_result):
   try:
    rows=core.validate(mode,get_result(),amount)
    cfg=mw.addonManager.getConfig(__name__) or {}
    cfg.setdefault('profiles',{})[registration]=profile
    if not manual:cfg.setdefault('choices',{})[pref_key]=dict(model=model,effort=effort)
    config.update(cfg)
    mw.addonManager.writeConfig(__name__,cfg)
    state['rows']=rows
    for idx,r in enumerate(rows):results.addItem(str(idx+1)+'   '+(r['approach'] if revision else r['front'][:84]))
    apply.setEnabled(True)
   except Exception as err:
    preview.setPlainText('No changes made. '+(str(err) if type(err) in (ValueError,plan.Problem) else type(err).__name__))
  if manual:
   dialog=QDialog(d);dialog.setWindowTitle("ChatGPT • manual transfer");dialog.resize(690,600)
   stack=QVBoxLayout(dialog)
   out=QPlainTextEdit();out.setReadOnly(True);out.setPlainText(core.manual_prompt(body));stack.addWidget(out)
   copy=QPushButton("Copy prompt to clipboard");stack.addWidget(copy)
   copy.clicked.connect(lambda:QApplication.clipboard().setText(out.toPlainText()))
   reply=QPlainTextEdit();reply.setPlaceholderText("Send the prompt in ChatGPT. Paste the complete JSON reply here.");stack.addWidget(reply)
   check=QPushButton("Validate and preview");stack.addWidget(check);check.clicked.connect(dialog.accept)
   if dialog.exec():receive(lambda:core.parse_paste(reply.toPlainText()))
   return
  confirm=QDialog(d);confirm.setWindowTitle('Review outgoing content • OpenAI');confirm.resize(720,530)
  layout=QVBoxLayout(confirm);view=QPlainTextEdit();view.setReadOnly(True);view.setPlainText(body);layout.addWidget(view)
  go=QPushButton('Send once using ChatGPT plan');go.clicked.connect(confirm.accept);layout.addWidget(go)
  if not confirm.exec():return
  controls=[profilebox,send,prompt,modelbox,choose if revision else count]+extras
  effortbox.setEnabled(False)
  for w in controls:w.setEnabled(False)
  preview.setPlainText('Waiting for response…')
  def done(future):
   if not d.isVisible():return
   effortbox.setEnabled(model==core.ASTRA)
   for w in controls:w.setEnabled(True)
   receive(future.result)
  mw.taskman.run_in_background(lambda:active.send(body),done)
 def commit():
  if not state.get('rows'):return
  if not revision:
   path,_=QFileDialog.getSaveFileName(d,'Save all previewed cards','Workbench.txt','Text files (*.txt)')
   if path:
    try:Path(path).write_text(core.export(state['rows']),encoding='utf8')
    except OSError as ex:return showInfo(str(ex))
    d.accept()
   return
  row=state['rows'][results.currentIndex()]
  if QMessageBox.question(d,'Apply edit','Replace the previewed passage in this note? All cards using this field will reflect the change.')!=QMessageBox.StandardButton.Yes:return
  if mw.col is not col:return showInfo('Collection changed. Reopen Workbench.')
  try:
   fresh=col.get_note(nid)
   if dict(fresh.items())!=snapshot or fresh.mid!=note.mid:return showInfo('Note changed. Reopen Workbench to avoid overwriting edits.')
   name=state['name'];fresh[name]=core.patch(snapshot[name],state['i'],state['j'],row['replacement'])
   col.update_note(fresh)
  except Exception as ex:return showInfo('Could not confirm the update. Check the note. '+type(ex).__name__)
  d.accept();mw.reset()
 send.clicked.connect(request);apply.clicked.connect(commit);d.exec()
action=QAction('Workbench • ChatGPT account',mw)
action.triggered.connect(lambda checked=False:account_dialog())
mw.form.menuTools.addAction(action)
for title,mode in [('Workbench • Revise current note','revise'),('Workbench • Draft cards','generate')]:
 action=QAction(title,mw);action.triggered.connect(lambda checked=False,m=mode:run(m));mw.form.menuTools.addAction(action)

for title,mode in [('Draft cards','generate'),('Revise current note','revise')]:
 action=QAction('Workbench • Manual • '+title,mw)
 action.triggered.connect(lambda checked=False,m=mode:run(m,manual=True))
 mw.form.menuTools.addAction(action)

def clear_session(*args):
 global session
 session=None
gui_hooks.profile_will_close.append(clear_session)
