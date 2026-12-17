"""Compose a single, inspectable request from locally bundled teaching skills."""
from pathlib import Path

ROOT = Path(__file__).with_name("skills")
GOALS = {
    "auto": "Automatic · infer from the task",
    "recall": "Recall or produce",
    "explain": "Explain or distinguish",
    "apply": "Solve, build or perform",
    "interpret": "Interpret or evaluate",
}
FILES = ("author/SKILL.md", "revise/SKILL.md") + tuple(
    f"author/{key}.md" for key in GOALS if key != "auto"
)


def instructions(mode, goal="auto"):
    if mode not in ("generate", "revise") or goal not in GOALS:
        raise ValueError("Unknown operation or learning goal.")
    if mode == "revise":
        paths = ["revise/SKILL.md"]
    else:
        paths = ["author/SKILL.md"]
        paths.extend(f"author/{key}.md" for key in GOALS
                     if key != "auto" and goal in ("auto", key))
    sections = [(ROOT / path).read_text(encoding="utf8") for path in paths]
    if mode == "generate":
        sections.insert(1, "Use the applicable guidance only. These examples illustrate teaching choices.")
    return "\n\n".join(sections)
