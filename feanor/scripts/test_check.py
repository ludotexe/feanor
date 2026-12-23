import tempfile
import unittest
from pathlib import Path

import check

GOOD = """---
name: link-checker
description: Checks links in a doc. Use when asked to check links.
tools: Read, Grep
model: haiku
maxTurns: 10
---
Reply in the language of the user.
Done when: every link is listed with its result.
Verify each link.
"""


class AgentChecks(unittest.TestCase):
    def run_on(self, text):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "link-checker.md"
            path.write_text(text, encoding="utf-8")
            return check.lint_agent(path)

    def test_good_agent_is_clean(self):
        self.assertEqual(self.run_on(GOOD), ([], []))

    def test_missing_tools_is_error(self):
        errors, _ = self.run_on(GOOD.replace("tools: Read, Grep\n", ""))
        self.assertTrue(any("inherit" in e for e in errors))

    def test_yaml_list_of_tools_is_read(self):
        text = GOOD.replace("tools: Read, Grep", "tools:\n- Read\n- Bash")
        errors, warnings = self.run_on(text)
        self.assertEqual(errors, [])
        self.assertTrue(any("Bash" in w for w in warnings))

    def test_write_tool_is_warned(self):
        _, warnings = self.run_on(GOOD.replace("Read, Grep", "Read, Bash"))
        self.assertTrue(any("Bash" in w for w in warnings))

    def test_long_instructions_fail(self):
        errors, _ = self.run_on(GOOD + "line\n" * 70)
        self.assertTrue(any("lines" in e for e in errors))

    def test_secret_fails(self):
        errors, _ = self.run_on(GOOD + "pass" + "word: " + "x" * 12 + "\n")
        self.assertTrue(any("credential" in e for e in errors))

    def test_placeholder_fails(self):
        errors, _ = self.run_on(GOOD + "<One action.>\n")
        self.assertTrue(any("placeholder" in e for e in errors))


class SkillChecks(unittest.TestCase):
    def test_whenever_counts_as_when(self):
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root) / "link-checker"
            folder.mkdir()
            (folder / "SKILL.md").write_text(
                "---\nname: link-checker\ndescription: Checks links. Use whenever links matter.\n---\n"
                "Reply in the user's language. Check each link.\n", encoding="utf-8")
            self.assertEqual(check.lint(folder), ([], []))


if __name__ == "__main__":
    unittest.main()
