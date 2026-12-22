"""Opt-in marketplace integration test. Requires installed Claude Code and Codex CLIs."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--remote", action="store_true", help="test the public GitHub default branch")
    parser.add_argument("--codex", default="codex")
    args = parser.parse_args()
    manifest = json.loads((ROOT / ".claude-plugin/plugin.json").read_text("utf8"))
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text("utf8"))
    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp).resolve()
        src = home / "source"
        for name in (".claude-plugin", "skills"):
            shutil.copytree(ROOT / name, src / name, ignore=shutil.ignore_patterns("__pycache__"))
        env = dict(os.environ, HOME=str(home), USERPROFILE=str(home),
                   CLAUDE_CONFIG_DIR=str(home / ".claude"), CODEX_HOME=str(home / ".codex"),
                   DISABLE_TELEMETRY="1", DO_NOT_TRACK="1", GIT_TERMINAL_PROMPT="0")
        for agent, directory, remote in [
            ("claude", ".claude", "Raider2000/intent-flow"),
            (args.codex, ".codex", manifest["repository"] + ".git"),
        ]:
            cli = shutil.which(agent)
            if not cli:
                raise RuntimeError(f"Missing CLI: {agent}")
            profile = home / directory
            profile.mkdir(exist_ok=True)
            package = manifest["name"] + "@" + market["name"]
            for command in [
                ["marketplace", "add", remote if args.remote else str(src)],
                ["install" if directory == ".claude" else "add", package],
            ]:
                subprocess.run([cli, "plugin", *command], cwd=home, env=env, check=True, timeout=120)
            cache = profile / "plugins/cache" / market["name"] / manifest["name"] / manifest["version"]
            for path in src.rglob("*"):
                if path.is_file():
                    installed = cache / path.relative_to(src)
                    if path.suffix == ".png":
                        matches = path.read_bytes() == installed.read_bytes()
                    else:
                        matches = path.read_text("utf8") == installed.read_text("utf8")
                    if not matches:
                        raise RuntimeError(f"Content mismatch: {installed}")
            print(f"{directory} verified {package} {manifest['version']}")


if __name__ == "__main__":
    main()
