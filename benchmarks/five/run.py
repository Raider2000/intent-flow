"""Run 20 paid CLI requests. Keep the output directory private."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import random
import subprocess
import tempfile

from prompt import CASES, prompt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--codex", default="codex")
    args = parser.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    commands = {
        "Claude": ["claude", "-p", "--tools", "", "--strict-mcp-config",
                   "--setting-sources", "project", "--no-session-persistence",
                   "--output-format", "json"],
        "Codex": [args.codex, "exec", "--ignore-user-config", "--ephemeral",
                  "--skip-git-repo-check", "-s", "read-only", "-"],
    }
    rng = random.SystemRandom()
    jobs = {}
    for case in CASES:
        pairs = [(agent, variant) for agent in commands for variant in ("baseline", "skill")]
        rng.shuffle(pairs)
        for label, pair in zip("ABCD", pairs):
            jobs[case + label] = pair
    (out / "key.json").write_text(json.dumps(jobs, indent=2), "utf8")

    def run(name):
        agent, variant = jobs[name]
        with tempfile.TemporaryDirectory() as work:
            result = subprocess.run(commands[agent], cwd=work, input=prompt(name[:-1], variant),
                                    text=True, encoding="utf8", errors="replace",
                                    capture_output=True, timeout=180)
        if result.returncode or not result.stdout.strip():
            (out / (name + ".err")).write_text(result.stderr, "utf8")
            raise RuntimeError(name)
        answer = result.stdout
        if agent == "Claude":
            data = json.loads(answer)
            if data.get("is_error"):
                raise RuntimeError(name)
            answer = data["result"]
            model = list(data.get("modelUsage", {}))
        else:
            model = [s for s in result.stderr.splitlines() if s.startswith("model:")]
        (out / (name + ".model")).write_text(str(model), "utf8")
        (out / (name + ".txt")).write_text(answer.strip(), "utf8")
        print(name, flush=True)

    order = list(jobs)
    rng.shuffle(order)
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(run, order))


if __name__ == "__main__":
    main()
