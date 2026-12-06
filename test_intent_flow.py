import re
import subprocess
import tempfile
import unittest
from pathlib import Path

import install

ROOT = Path(__file__).resolve().parent
SKILL_DIR = ROOT / "skill" / "intent-flow"


class RepoTest(unittest.TestCase):
    def test_private_content_is_ignored_by_git(self):
        done = subprocess.run(["git", "check-ignore", "-q", "private/x/intent.md"], cwd=ROOT)
        self.assertEqual(done.returncode, 0)

    def test_skill_has_frontmatter_name(self):
        text = (SKILL_DIR / "SKILL.md").read_text("utf-8")
        self.assertTrue(text.startswith("---\nname: intent-flow\n"))

    def test_templates_exist(self):
        for name in ("intent", "use-case", "evidence", "ideas"):
            self.assertTrue((SKILL_DIR / "templates" / f"{name}.md").is_file(), name)

    def test_templates_carry_status_values(self):
        templates = SKILL_DIR / "templates"
        self.assertIn("proposed", (templates / "use-case.md").read_text("utf-8"))
        self.assertIn("not verifiable", (templates / "evidence.md").read_text("utf-8"))


    def test_skill_is_limited_to_projects_that_point_to_it(self):
        text = (SKILL_DIR / "SKILL.md").read_text("utf-8")
        self.assertIn("applies only where instructions covering the current folder point to it", text)
        self.assertNotIn("projects.md", text)

    def test_skill_warns_about_transcript_archives(self):
        text = (SKILL_DIR / "SKILL.md").read_text("utf-8")
        self.assertIn("session transcript", text)

    def test_skill_frontmatter_restricts_triggering(self):
        text = (SKILL_DIR / "SKILL.md").read_text("utf-8")
        self.assertIn("ONLY when instructions covering the current folder point to intent-flow", text)

    def test_skill_prevents_bundled_approval_and_unresolved_proposals(self):
        text = (SKILL_DIR / "SKILL.md").read_text("utf-8")
        self.assertIn("Never bundle approval", text)
        self.assertIn("unresolved", text)


class PublicTreeTest(unittest.TestCase):
    EXAMPLE = ROOT / "examples" / "tool-library"
    DOCUMENTS = {"intent": "docs/intent/intent.md",
                 "use-case": "docs/intent/use-cases/UC-01-borrow-a-tool.md",
                 "evidence": "docs/intent/evidence.md",
                 "ideas": "docs/intent/ideas.md"}

    def tracked(self):
        done = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True)
        paths = [ROOT / name for name in done.stdout.decode("utf-8").split("\0") if name]
        return [path for path in paths if path.is_file()]

    def test_no_machine_paths_or_intranet_hosts(self):
        for path in self.tracked():
            text = path.read_text("utf-8")
            for pattern in (r"[A-Z]:\\Users\\", r"\.intranet\."):
                self.assertIsNone(re.search(pattern, text), f"{pattern} in {path}")

    def test_example_follows_templates(self):
        for template, document in self.DOCUMENTS.items():
            shape = (SKILL_DIR / "templates" / f"{template}.md").read_text("utf-8")
            text = (self.EXAMPLE / document).read_text("utf-8")
            for line in shape.splitlines():
                if line.startswith("## ") or (line.startswith("| ") and "---" not in line):
                    self.assertIn(line, text, document)

    def test_example_is_labelled_fictional(self):
        self.assertIn("fictional", (self.EXAMPLE / "README.md").read_text("utf-8"))

    def test_license(self):
        text = (ROOT / "LICENSE").read_text("utf-8")
        self.assertIn("MIT License", text)
        self.assertIn("Daniel Schmitt", text)

    def test_example_pointer_matches_installer(self):
        text = (self.EXAMPLE / "AGENTS.md").read_text("utf-8").replace("\r\n", "\n")
        expected = f"{install.BEGIN}\n{install.pointer(None, 'docs/intent', 'English', False)}\n{install.END}\n"
        self.assertEqual(text, expected)


class InstallTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.targets = [self.home / ".claude" / "CLAUDE.md",
                        self.home / ".codex" / "AGENTS.md",
                        self.home / ".gemini" / "GEMINI.md"]

    def write(self, path, data):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def test_copies_skill_to_both_dirs(self):
        install.install(self.home)
        for base in (".claude", ".agents"):
            skill = self.home / base / "skills" / "intent-flow"
            self.assertTrue((skill / "SKILL.md").is_file(), base)
            self.assertTrue((skill / "templates" / "intent.md").is_file(), base)

    def project_dir(self):
        path = self.home / "work" / "demo"
        path.mkdir(parents=True)
        return path

    def test_plain_install_writes_no_instructions(self):
        install.install(self.home)
        for target in self.targets:
            self.assertFalse(target.exists(), target)

    def test_second_run_changes_nothing(self):
        project = self.project_dir()
        install.install(self.home, project=project)
        self.assertEqual(install.install(self.home, project=project), ([], []))

    def test_project_gets_block_and_claude_import(self):
        project = self.project_dir()
        install.install(self.home, project=project)
        text = (project / "AGENTS.md").read_text("utf-8")
        for part in ("intent-flow", "docs/intent", "English",
                     "~/.claude/skills/intent-flow/SKILL.md",
                     "closed (Check)", "proven (Map)"):
            self.assertIn(part, text)
        self.assertEqual((project / "CLAUDE.md").read_bytes(), b"@AGENTS.md\n")
        self.assertFalse(self.targets[0].exists())

    def test_existing_claude_file_is_left_alone_with_note(self):
        project = self.project_dir()
        self.write(project / "CLAUDE.md", b"own rules\r\n")
        _, notes = install.install(self.home, project=project)
        self.assertEqual((project / "CLAUDE.md").read_bytes(), b"own rules\r\n")
        self.assertIn("@AGENTS.md", " ".join(notes))

    def test_rerun_with_other_location_updates_one_block(self):
        project = self.project_dir()
        install.install(self.home, project=project)
        install.install(self.home, project=project, intents="notes/why")
        text = (project / "AGENTS.md").read_text("utf-8")
        self.assertEqual(text.count("<!-- INTENT:BEGIN -->"), 1)
        self.assertIn("notes/why", text)
        self.assertNotIn("docs/intent", text)

    def test_personal_block_is_scoped_to_folder(self):
        folder = self.project_dir()
        install.install(self.home, personal=folder, intents="_Intent", confidential=True)
        for target in self.targets:
            text = target.read_text("utf-8")
            self.assertIn(f"only inside `{folder.resolve()}`", text)
            self.assertIn("never into git", text)
            self.assertIn("shared/external knowledge bases", text)
        self.assertFalse((folder / "AGENTS.md").exists())

    def test_missing_directory_writes_nothing(self):
        for option in ("project", "personal"):
            with self.assertRaises(ValueError):
                install.install(self.home, **{option: self.home / "nowhere"})
        self.assertEqual(list(self.home.iterdir()), [])

    def test_keeps_foreign_text_and_crlf(self):
        original = "<!-- OTHER:BEGIN -->\r\nText ü\r\n<!-- OTHER:END -->\r\n".encode("utf-8")
        self.write(self.targets[1], original)
        install.install(self.home, personal=self.project_dir())
        result = self.targets[1].read_bytes()
        self.assertTrue(result.startswith(original))
        self.assertNotIn(b"\n", result.replace(b"\r\n", b""))
        backup = self.targets[1].with_name("AGENTS.md.bak-intent")
        self.assertEqual(backup.read_bytes(), original)

    def test_command_line(self):
        project = self.project_dir()
        self.assertEqual(install.main(["--project", str(project)], self.home), 0)
        self.assertTrue((project / "AGENTS.md").is_file())
        self.assertEqual(install.main(["--project", str(self.home / "nowhere")], self.home), 1)

    def test_replaces_outdated_block_only(self):
        self.write(self.targets[0], b"before\n<!-- INTENT:BEGIN -->\nold\n<!-- INTENT:END -->\nafter\n")
        self.assertTrue(install.set_block(self.targets[0], "new"))
        self.assertEqual(self.targets[0].read_bytes(),
                         b"before\n<!-- INTENT:BEGIN -->\nnew\n<!-- INTENT:END -->\nafter\n")

    def test_unclosed_marker_aborts_without_any_change(self):
        broken = b"<!-- INTENT:BEGIN -->\nhalf\n"
        self.write(self.targets[2], broken)
        with self.assertRaises(ValueError):
            install.install(self.home, personal=self.project_dir())
        self.assertEqual(self.targets[2].read_bytes(), broken)
        self.assertFalse(self.targets[0].exists())
        self.assertFalse((self.home / ".claude" / "skills").exists())


if __name__ == "__main__":
    unittest.main()
