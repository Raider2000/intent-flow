"""Install the intent-flow skill toolbox and, on request, a pointer to it. Safe to rerun.

    python install.py                      copy all skills only
    python install.py --project DIR        also enable it in DIR/AGENTS.md
    python install.py --personal DIR       enable it for DIR in your own instruction files
"""
import argparse
import sys
from pathlib import Path

SKILLS = Path(__file__).resolve().parent / "skills"
BEGIN = "<!-- INTENT:BEGIN -->"
END = "<!-- INTENT:END -->"
SKILL_DIRS = (".claude/skills", ".agents/skills")
PERSONAL = (".claude/CLAUDE.md", ".codex/AGENTS.md", ".gemini/GEMINI.md")
IMPORT = "@AGENTS.md"


def pointer(scope, intents, language, confidential):
    """Text of the managed block. `scope` is a folder for personal files, None inside a project."""
    heading = f"## Intent flow (only inside `{scope}`)" if scope else "## Intent flow"
    inside = ("Outside that folder this block does not apply. Inside it, use"
              if scope else "This project uses")
    verb = "" if scope else " Use it"
    base = "that folder" if scope else "the project root"
    storage = f"Intent documents live in `{intents}` (relative paths start at {base}) and are written in {language}."
    if confidential:
        storage += (" They are confidential: never into git, memory, shared/external knowledge bases or a web query"
                    " (local single-user encrypted session archive only if explicitly accepted).")
    skill = f"the `intent-flow` skill (fallback: `~/{SKILL_DIRS[0]}/intent-flow/SKILL.md`)"
    lead = f"{inside} {skill} when:" if scope else f"{inside} {skill}.{verb} when:"
    return f"""{heading}

{lead}
- a new initiative or use case starts (`/intent-grill-me`, then `/intent-scout`),
- a spec or major deliverable is created or functionally changed (name use case and criterion),
- work is reported finished (report built vs. intent met separately),
- a use case is to be closed (`/intent-check`),
- you want a live status and gap view (`/intent-map`),
- you want the next task selected from current gaps (`/intent-next`).

{storage}"""


def _plan(path, body):
    """Return (old bytes, new bytes) for the managed block; raise on broken markers."""
    old = path.read_bytes() if path.exists() else b""
    text = old.decode("utf-8")
    newline = "\r\n" if "\r\n" in text else "\n"
    block = newline.join([BEGIN, *body.strip().splitlines(), END])
    start, end = text.find(BEGIN), text.find(END)
    if text.count(BEGIN) != text.count(END) or text.count(BEGIN) > 1 or end < start:
        raise ValueError(f"broken intent markers in {path}")
    if start >= 0:
        text = text[:start] + block + text[end + len(END):]
    else:
        gap = "" if not text else newline if text.endswith("\n") else newline * 2
        text += gap + block + newline
    return old, text.encode("utf-8")


def set_block(path, body, backup=True):
    """Write managed block if changed; return True when written."""
    old, new = _plan(path, body)
    if old == new:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    if backup and path.exists():
        path.with_name(path.name + ".bak-intent").write_bytes(old)
    path.write_bytes(new)
    return True


def _sync_skill_dir(source_root, target_root):
    """Copy `source_root` into `target_root` and prune stale files; return changed paths."""
    changed = []
    expected = set()
    for source in sorted(p for p in source_root.rglob("*") if p.is_file()):
        rel = source.relative_to(source_root)
        expected.add(rel)
        target = target_root / rel
        data = source.read_bytes()
        if not target.exists() or target.read_bytes() != data:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            changed.append(target)
    if target_root.exists():
        for existing in sorted((p for p in target_root.rglob("*") if p.is_file()), reverse=True):
            if existing.relative_to(target_root) not in expected:
                existing.unlink()
                changed.append(existing)
        for directory in sorted((p for p in target_root.rglob("*") if p.is_dir()), reverse=True):
            if not any(directory.iterdir()):
                directory.rmdir()
    return changed


def install(home, project=None, personal=None, intents="docs/intent",
            language="English", confidential=False):
    """Return (changed files, notes for the user). Nothing is written if anything is wrong."""
    if project and personal:
        raise ValueError("choose either a project or a personal folder")
    folder = project or personal
    if folder and not Path(folder).is_dir():
        raise ValueError(f"not a directory: {folder}")

    targets, body = [], ""
    if project:
        targets = [Path(project) / "AGENTS.md"]
        body = pointer(None, intents, language, confidential)
    elif personal:
        targets = [home / name for name in PERSONAL]
        body = pointer(Path(personal).resolve(), intents, language, confidential)
    for target in targets:
        _plan(target, body)

    changed, notes = [], []
    skill_dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    for base in SKILL_DIRS:
        for skill_dir in skill_dirs:
            changed += _sync_skill_dir(skill_dir, home / base / skill_dir.name)
    backup = bool(personal) or (bool(project) and not (Path(project) / ".git").exists())
    changed += [target for target in targets if set_block(target, body, backup=backup)]

    if project:
        claude = Path(project) / "CLAUDE.md"
        if not claude.exists():
            claude.write_bytes(f"{IMPORT}\n".encode("utf-8"))
            changed.append(claude)
        elif IMPORT not in claude.read_text("utf-8"):
            notes.append(f"{claude} does not import AGENTS.md. Add a line `{IMPORT}` "
                         "so that Claude Code sees the pointer.")
    return changed, notes


def main(argv, home):
    parser = argparse.ArgumentParser(description="Install the intent-flow skill toolbox.")
    where = parser.add_mutually_exclusive_group()
    where.add_argument("--project", type=Path, help="enable the flow in this project's AGENTS.md")
    where.add_argument("--personal", type=Path,
                       help="enable it for this folder in your own instruction files "
                            "(one folder only; a second call replaces the first)")
    parser.add_argument("--intents", default="docs/intent", help="where intent documents live")
    parser.add_argument("--language", default="English", help="language of intent documents")
    parser.add_argument("--confidential", action="store_true", help="keep intents out of git and the like")
    options = vars(parser.parse_args(argv))
    try:
        changed, notes = install(home, **options)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print("changed:", *changed or ["nothing"], sep="\n  ")
    for note in notes:
        print(f"note: {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:], Path.home()))
