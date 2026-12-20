"""Run the ownership audit without depending on a real home directory."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/sync-dotfiles/scripts/audit-local-skills.py"


class AuditTest(unittest.TestCase):
    def test_ownership_and_unexpected_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            repo = home / "source"
            (repo / "dot_agents").mkdir(parents=True)
            (repo / "dot_agents/dot_public-skill-manifest.toml").write_text("""
[[packages]]
source = 'example/skills'
install_agents = ["opencode", "claude-code"]
skills = ["linked", "broken"]

[[packages]]
source = "example/tools"
install_agents = ["codex"]
skills = [
    "local", # visible to Codex alone
]
""")
            (repo / ".chezmoiignore").write_text("{.agents,.claude}/skills/skip-*/\n!.agents/skills/skip-review\n")
            for name in ("linked", "local", "skip-ok", "skip-review"):
                (home / ".agents/skills" / name).mkdir(parents=True)
            (home / ".codex/skills/local").mkdir(parents=True)
            claude = home / ".claude/skills"
            claude.mkdir(parents=True)
            (claude / "linked").symlink_to("../../.agents/skills/linked")
            (claude / "broken").symlink_to("../../.agents/skills/broken")
            extension = home / "external/tool"
            extension.mkdir(parents=True)
            (extension / "SKILL.md").write_text("extension")
            (home / ".agents/skills/tool").symlink_to(extension)

            result = subprocess.check_output(
                [sys.executable, SCRIPT, "--repo", repo],
                env={**os.environ, "HOME": str(home)}, text=True,
            )
            self.assertEqual(set(result.splitlines()[1:]), {
                "- .agents/skills/local", "- .agents/skills/skip-review", "- .claude/skills/broken",
            })
            self.assertTrue((claude / "broken").is_symlink())
