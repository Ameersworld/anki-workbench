"""Local subject presets. Only explicitly applied learner context leaves this panel."""
from aqt.qt import (QDialog, QFormLayout, QComboBox, QLineEdit, QPushButton,
                    QHBoxLayout, QMessageBox, QLabel)
from .vault import digest

LEVELS = ["", "New to this topic", "Recognise terms, need the basics",
          "Understand basics, need help applying them", "Can apply independently",
          "Experienced, exploring limits and trade-offs"]
OUTCOMES = ["", "Recall accurately", "Understand the mechanism", "Explain independently",
            "Apply independently", "Diagnose and troubleshoot", "Compare options",
            "Prepare for an interview or exam", "Develop deeper expertise"]


def edit(parent, mw, current):
    manager = mw.addonManager
    scope = digest(str(mw.pm.profileFolder()))
    def config():
        return manager.getConfig(__package__) or {}
    def records():
        return config().get("learners", {}).get(scope, {})
    dialog = QDialog(parent)
    dialog.setWindowTitle("Learning profile")
    dialog.setMinimumWidth(470)
    form = QFormLayout(dialog)
    saved = QComboBox()
    name = QLineEdit()
    level, outcome = QComboBox(), QComboBox()
    for box, options in [(level, LEVELS), (outcome, OUTCOMES)]:
        box.setEditable(True)
        box.addItems(options)
        box.lineEdit().setPlaceholderText("Choose or type your own")
    notes = QLineEdit()
    notes.setPlaceholderText("Optional background or preferences")
    for title, widget in [("Saved profile", saved), ("Subject", name),
                          ("Familiarity", level), ("Objective", outcome), ("Context", notes)]:
        form.addRow(title, widget)
    info = QLabel("Use for this draft leaves saved profiles unchanged. Only the applied details are sent.")
    info.setWordWrap(True)
    form.addRow(info)
    buttons = QHBoxLayout()
    form.addRow(buttons)
    def load(data):
        name.setText(data.get("subject", ""))
        level.setCurrentText(data.get("familiarity", ""))
        outcome.setCurrentText(data.get("objective", ""))
        notes.setText(data.get("context", ""))
    def refresh():
        saved.blockSignals(True)
        saved.clear()
        saved.addItem("New or temporary")
        saved.addItems(sorted(records(), key=str.casefold))
        saved.blockSignals(False)
    def persist(key, data):
        cfg = config()
        presets = cfg.setdefault("learners", {}).setdefault(scope, {})
        if data is None:
            presets.pop(key, None)
        else:
            presets[key] = data
        manager.writeConfig(__package__, cfg)
    def confirm(message):
        return QMessageBox.question(dialog,"Learning profile",message)==QMessageBox.StandardButton.Yes
    def apply(save=False):
        key = name.text().strip()
        values = dict(subject=key, familiarity=level.currentText().strip(),
                      objective=outcome.currentText().strip(), context=notes.text().strip())
        values = {k:v for k,v in values.items() if v}
        if save:
            if not key:
                info.setText("Enter a subject to save this profile.")
                return
            if key in records() and not confirm("Replace the saved profile for "+key+"?"):
                return
            persist(key, values)
        current.clear()
        current.update(values)
        dialog.accept()
    def remove():
        if saved.currentIndex() < 1:
            return
        key = saved.currentText()
        if confirm("Delete "+key+" from saved profiles?"):
            persist(key, None)
            if current.get("subject")==key:
                current.clear()
            refresh()
            load({})
    refresh()
    saved.setCurrentIndex(max(0,saved.findText(current.get("subject",""))))
    load(current)
    saved.currentIndexChanged.connect(lambda i: load(records().get(saved.currentText(),{}) if i>0 else {}))
    for label, action in [("Delete saved",remove),("Clear profile",lambda:(load({}),apply())),
                          ("Save and use",lambda:apply(True)),("Use for this draft",lambda:apply())]:
        button = QPushButton(label)
        button.setAutoDefault(False)
        buttons.addWidget(button)
        button.clicked.connect(lambda checked=False, fn=action:fn())
    dialog.exec()
