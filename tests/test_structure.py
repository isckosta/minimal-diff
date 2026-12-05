import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/minimal-diff"


class StructureTests(unittest.TestCase):
    def test_skill_metadata(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        match = re.match(r"\A---\nname: minimal-diff\ndescription: >\n((?:  [^\n]+\n)+)---\n", skill)
        self.assertIsNotNone(match, "Expected the current SKILL.md frontmatter")
        self.assertLessEqual(len(" ".join(match.group(1).split())), 1024)

    def test_adapter_references(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        references = set(re.findall(r"\]\((references/integrations/[^)]+\.md)\)", skill))
        self.assertTrue({"kiro.md", "spec-kit.md", "superpowers.md"} <=
                        {Path(path).name for path in references})
        self.assertEqual(references, {
            path.relative_to(SKILL).as_posix()
            for path in (SKILL / "references/integrations").glob("*.md")
        })
        for path in references:
            with self.subTest(path=path):
                self.assertTrue((SKILL / path).is_file())
                self.assertIn(f"](skills/minimal-diff/{path})", readme)

    def test_distribution_license(self):
        self.assertEqual((ROOT / "LICENSE").read_bytes(), (SKILL / "LICENSE").read_bytes())

    def test_readme_mirror(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(readme.count(f"```markdown\n{skill}```"), 1)

    def test_eval_fixtures(self):
        data = json.loads((ROOT / "evals/evals.json").read_text(encoding="utf-8"))
        self.assertEqual(data["skill_name"], "minimal-diff")
        cases = data["evals"]
        self.assertTrue(cases)
        self.assertEqual(len({case["id"] for case in cases}), len(cases))
        for case in cases:
            with self.subTest(case=case["id"]):
                self.assertIs(type(case["id"]), int)
                for field in ("prompt", "expected_output"):
                    self.assertIsInstance(case[field], str)
                    self.assertTrue(case[field].strip())
                self.assertTrue(case["assertions"])
                for assertion in case["assertions"]:
                    self.assertIsInstance(assertion, str)
                    self.assertTrue(assertion.strip())
                self.assertTrue(case["files"])
                for path in case["files"]:
                    self.assertTrue((ROOT / path).is_file(), path)
                    self.assertTrue((ROOT / path).resolve().is_relative_to(ROOT))


if __name__ == "__main__":
    unittest.main()
