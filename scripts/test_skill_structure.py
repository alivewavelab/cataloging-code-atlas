from pathlib import Path
import re
import unittest

SKILL = Path(__file__).resolve().parents[1] / "SKILL.md"


class SkillStructureTests(unittest.TestCase):
    def test_frontmatter_is_trigger_focused(self) -> None:
        source = SKILL.read_text(encoding="utf-8")
        match = re.match(r"^---\n(.*?)\n---", source, flags=re.DOTALL)
        self.assertIsNotNone(match)
        entries = {}
        for line in match.group(1).splitlines():
            key, value = line.split(":", 1)
            entries[key.strip()] = value.strip()
        self.assertEqual(set(entries), {"name", "description"})
        self.assertEqual(entries["name"], "cataloging-code-atlas")
        self.assertLessEqual(len(entries["name"]), 64)
        self.assertTrue(entries["description"].startswith("Use when"))
        self.assertLessEqual(len(entries["description"]), 1024)
        self.assertNotIn("transplant", entries["description"].lower())

    def test_required_headings_and_hard_rules_exist(self) -> None:
        source = SKILL.read_text(encoding="utf-8")
        for heading in (
            "## 何时用 / 不用",
            "## 硬性规定",
            "## 工作流",
            "## 子 Agent prompt 骨架",
            "## 账本最小节序",
            "## 和产品总图的边界",
            "## 常见借口",
        ):
            self.assertIn(heading, source)
        self.assertIn("全量清单", source)
        self.assertIn("先账本后结论", source)
        self.assertIn("ref-<主题>", source)
        self.assertIn("不要评价移植", source)
        self.assertLessEqual(len(source.splitlines()), 200)


if __name__ == "__main__":
    unittest.main()
