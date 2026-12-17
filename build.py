"""Build the local Anki Desktop installable from a fixed list of public files."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parent
public = ("__init__.py", "plan.py", "core.py", "generate.md", "revise.md", "config.json", "manifest.json")
if __name__ == "__main__":
    target = root / "Anki-Workbench-0.2.ankiaddon"
    with ZipFile(target, "w", ZIP_DEFLATED) as out:
        for name in public:
            out.write(root / "addon" / name, name)
        for name in ("README.md", "LICENSE"):
            out.write(root / name, name)
    print(target.name)
