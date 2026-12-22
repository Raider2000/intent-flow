import json
from pathlib import Path
import struct
import tempfile
import unittest

import install


ROOT = Path(__file__).resolve().parent
PLUGIN = ROOT / ".claude-plugin"


class DistributionTests(unittest.TestCase):
    def test_marketplace_resolves_to_versioned_toolbox(self):
        manifest = json.loads((PLUGIN / "plugin.json").read_text("utf8"))
        market = json.loads((PLUGIN / "marketplace.json").read_text("utf8"))
        entry, = market["plugins"]
        self.assertEqual(entry["name"], manifest["name"])
        self.assertEqual((ROOT / entry["source"]).resolve(), ROOT)
        self.assertEqual((ROOT / manifest["skills"]).resolve(), ROOT / "skills")
        self.assertEqual(market["owner"], manifest["author"])
        self.assertTrue((ROOT / "docs" / "releases" / (manifest["version"] + ".md")).is_file())
        readme = (ROOT / "README.md").read_text("utf8")
        self.assertIn(f'{entry["name"]}@{market["name"]}', readme)
        self.assertIn(f'/{entry["name"]}:intent-next', readme)

    def test_directory_icon(self):
        icon = (PLUGIN / "icon.png").read_bytes()
        self.assertEqual(icon[:8], b"\x89PNG\r\n\x1a\n")
        width, height = struct.unpack(">II", icon[16:24])
        self.assertEqual(width, height)
        self.assertTrue(512 <= width <= 2048)
        self.assertLess(len(icon), 2_000_000)

    def test_both_install_targets_include_all_helpers_and_templates(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            changed, _ = install.install(home)
            self.assertTrue(changed)
            self.assertFalse(install.install(home)[0])
            for dest in (".claude/skills", ".agents/skills"):
                for skill in (ROOT / "skills").iterdir():
                    if skill.is_dir():
                        target = home / dest / skill.name
                        for source in skill.rglob("*"):
                            if source.is_file() and "__pycache__" not in source.parts:
                                self.assertEqual((target / source.relative_to(skill)).read_bytes(),
                                                 source.read_bytes())
