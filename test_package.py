"""Build and check the distributable without importing Anki."""
import json
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile
from build import public

root = Path(__file__).resolve().parent
name = subprocess.check_output([sys.executable, "build.py"], cwd=root, text=True).strip()
expected = {path: root / "addon" / path for path in public}
for path in ("README.md", "EVALUATION.md", "LICENSE", "docs/workbench.svg"):
    expected[path] = root / path
with ZipFile(root / name) as package:
    assert package.testzip() is None
    assert sorted(package.namelist()) == sorted(expected)
    for path, source in expected.items():
        assert package.read(path) == source.read_bytes(), path
    manifest = json.loads(package.read("manifest.json"))
    assert manifest["package"] == "devops_anki_workbench"
    assert name == "Anki-Workbench-" + manifest["name"].split()[-1] + ".ankiaddon"
    assert json.loads(package.read("config.json")) == {}
print("Verified", name, "and", len(expected), "files")
