"""Build the local Anki Desktop installable from a fixed list of public files."""
from pathlib import Path
import runpy
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent
public = ("__init__.py", "plan.py", "vault.py", "learner.py", "core.py", "teaching.py", "config.json", "manifest.json")
public += tuple("skills/" + path for path in runpy.run_path(str(root / "addon/teaching.py"))["FILES"])
if __name__ == "__main__":
    target = root / "Anki-Workbench-0.6.0.ankiaddon"
    with ZipFile(target, "w", ZIP_DEFLATED) as out:
        for name in public:
            out.write(root / "addon" / name, name)
        for name in ("README.md", "LICENSE", "docs/workbench.svg", "EVALUATION.md"):
            out.write(root / name, name)
    print(target.name)
