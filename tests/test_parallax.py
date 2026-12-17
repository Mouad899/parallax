"""Unit tests for check_coverage.py and Parallax skill package integrity."""

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_ROOT / "skills" / "parallax"
SCRIPT_PATH = SKILL_DIR / "scripts" / "check_coverage.py"


def run_checker(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT_PATH), *[str(a) for a in args]],
        capture_output=True,
        text=True,
        check=False,
    )


def make_item(item_id, state="passed", depends_on=None, result="Observed in local test"):
    item = {
        "id": item_id,
        "promise": f"Promise for {item_id}",
        "evidence": f"Evidence for {item_id}",
        "decision": f"Decision for {item_id}",
        "check": f"Check for {item_id}",
        "fallback": f"Fallback for {item_id}",
        "state": state,
    }
    if depends_on is not None:
        item["depends_on"] = depends_on
    if state != "planned":
        item["result"] = result
    return item


def github_slug(heading_text):
    slug = heading_text.strip().lower()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = re.sub(r"\s+", "-", slug)
    return slug


def extract_headings(md_text):
    headings = set()
    in_fence = False
    for line in md_text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if match:
            headings.add(github_slug(match.group(1)))
    return headings


def extract_relative_links(md_text):
    links = []
    in_fence = False
    for line in md_text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for match in re.finditer(r"!?\[[^\]]*\]\(([^)]+)\)", line):
            target = match.group(1).strip()
            if not target.startswith(("http://", "https://", "mailto:", "#")):
                links.append(target)
    return links


class CheckCoverageTests(unittest.TestCase):
    def write_record(self, payload, encoding="utf-8"):
        tmp = tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".json",
            encoding=encoding,
            delete=False,
        )
        self.addCleanup(lambda p=Path(tmp.name): p.unlink(missing_ok=True))
        if isinstance(payload, str):
            tmp.write(payload)
        else:
            json.dump(payload, tmp)
        tmp.close()
        return Path(tmp.name)

    def test_plan_mode_accepts_planned_items_but_delivery_flags_them(self):
        path = self.write_record([
            make_item("age", state="planned"),
            make_item("report", state="planned", depends_on=["age"]),
        ])

        plan_res = run_checker(path, "--plan")
        self.assertEqual(plan_res.returncode, 0, plan_res.stdout + plan_res.stderr)
        self.assertIn("Plan record | 2 items | 0 need attention", plan_res.stdout)

        delivery_res = run_checker(path)
        self.assertEqual(delivery_res.returncode, 1)
        self.assertIn("age | check has not run", delivery_res.stdout)
        self.assertIn("report | recheck after age | check has not run", delivery_res.stdout)
        self.assertIn("Delivery record | 2 items | 2 need attention", delivery_res.stdout)

    def test_delivery_passes_when_all_items_passed(self):
        path = self.write_record([
            make_item("age", state="passed"),
            make_item("report", state="passed", depends_on=["age"]),
        ])
        res = run_checker(path)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertIn("Delivery record | 2 items | 0 need attention", res.stdout)

    def test_changed_cascades_transitively_and_does_not_mutate_file(self):
        path = self.write_record([
            make_item("source", state="passed"),
            make_item("age", state="passed", depends_on=["source"]),
            make_item("export", state="passed", depends_on=["age"]),
            make_item("unrelated", state="passed"),
        ])
        before = path.read_text(encoding="utf-8")

        res = run_checker(path, "--changed", "source")
        self.assertEqual(res.returncode, 1)
        self.assertIn("source | input changed, recheck this item", res.stdout)
        self.assertIn("age | recheck after source", res.stdout)
        self.assertIn("export | recheck after age", res.stdout)
        self.assertNotIn("unrelated", res.stdout)
        self.assertIn("3 need attention", res.stdout)
        self.assertEqual(path.read_text(encoding="utf-8"), before)

    def test_failed_and_blocked_propagate_downstream(self):
        path = self.write_record([
            make_item("a", state="failed", result="Timeout on retry"),
            make_item("b", state="passed", depends_on=["a"]),
            make_item("c", state="blocked", result="Missing fixture"),
        ])
        res = run_checker(path, "--plan")
        self.assertEqual(res.returncode, 1)
        self.assertIn("a | failed", res.stdout)
        self.assertIn("b | recheck after a", res.stdout)
        self.assertIn("c | blocked", res.stdout)

    def test_utf8_bom_file_is_supported(self):
        path = self.write_record([make_item("age", state="passed")], encoding="utf-8-sig")
        res = run_checker(path)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

    def test_work_record_embedded_example_is_valid_plan(self):
        work_record = (SKILL_DIR / "references" / "work-record.md").read_text(encoding="utf-8")
        match = re.search(r"```json\s*(\[.*?\])\s*```", work_record, re.DOTALL)
        self.assertIsNotNone(match, "Expected an embedded JSON coverage example in work-record.md")
        path = self.write_record(match.group(1))
        res = run_checker(path, "--plan")
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertIn("Plan record | 2 items | 0 need attention", res.stdout)

    def test_invalid_inputs_return_exit_code_2(self):
        planned_with_result = make_item("a", state="planned")
        planned_with_result["result"] = "Should not be set yet"

        passed_without_result = make_item("a", state="passed")
        del passed_without_result["result"]

        unknown_field = make_item("a", state="passed")
        unknown_field["extra"] = "nope"

        cases = {
            "empty_array": [],
            "non_array": {"id": "a"},
            "non_object_item": ["not-an-object"],
            "unknown_field": [unknown_field],
            "missing_text_field": [{**make_item("a"), "fallback": "   "}],
            "duplicate_id": [make_item("a"), make_item("a")],
            "whitespace_id": [make_item("has space")],
            "invalid_state": [make_item("a", state="unknown")],
            "planned_with_result": [planned_with_result],
            "passed_without_result": [passed_without_result],
            "repeated_dependency": [make_item("a"), make_item("b", depends_on=["a", "a"])],
            "unknown_dependency": [make_item("a", depends_on=["missing"])],
            "cycle": [
                make_item("a", depends_on=["b"]),
                make_item("b", depends_on=["a"]),
            ],
            "duplicate_json_key": (
                '[{"id":"a","id":"a","promise":"p","evidence":"e",'
                '"decision":"d","check":"c","fallback":"f","state":"planned"}]'
            ),
        }

        for name, payload in cases.items():
            with self.subTest(case=name):
                path = self.write_record(payload)
                res = run_checker(path)
                self.assertEqual(res.returncode, 2, f"{name}: {res.stdout} {res.stderr}")
                self.assertIn("Invalid record |", res.stderr)

    def test_unknown_changed_id_returns_exit_code_2(self):
        path = self.write_record([make_item("a", state="passed")])
        res = run_checker(path, "--changed", "nonexistent")
        self.assertEqual(res.returncode, 2)
        self.assertIn("Unknown IDs", res.stderr)

    def test_missing_file_returns_exit_code_2(self):
        res = run_checker(REPO_ROOT / "does-not-exist-coverage.json")
        self.assertEqual(res.returncode, 2)
        self.assertIn("Invalid record |", res.stderr)


class SkillPackageIntegrityTests(unittest.TestCase):
    def test_skill_frontmatter_and_conciseness(self):
        skill_md = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        lines = skill_md.splitlines()
        self.assertLess(len(lines), 500, "SKILL.md should stay concise under 500 lines")

        fm_match = re.match(r"^---\n(.*?)\n---\n", skill_md, re.DOTALL)
        self.assertIsNotNone(fm_match, "SKILL.md must begin with YAML frontmatter")
        fm = fm_match.group(1)

        name_match = re.search(r"^name:\s*(\S+)\s*$", fm, re.MULTILINE)
        self.assertIsNotNone(name_match)
        self.assertEqual(name_match.group(1), SKILL_DIR.name)

        desc_match = re.search(r'^description:\s*"([^"]+)"\s*$', fm, re.MULTILINE)
        self.assertIsNotNone(desc_match)
        self.assertLessEqual(len(desc_match.group(1)), 1024)

        self.assertRegex(fm, r"(?m)^license:\s*MIT\s*$")
        self.assertRegex(fm, r'(?m)^\s+version:\s*"4\.0\.0"\s*$')

    def test_codex_config_keeps_explicit_invocation(self):
        openai_yaml = (SKILL_DIR / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertIn('display_name: "Parallax"', openai_yaml)
        self.assertIn("allow_implicit_invocation: false", openai_yaml)

    def test_all_relative_markdown_links_and_anchors_resolve(self):
        md_files = [
            REPO_ROOT / "README.md",
            REPO_ROOT / "CONTRIBUTING.md",
            SKILL_DIR / "SKILL.md",
            SKILL_DIR / "INSTALL.md",
            *sorted((SKILL_DIR / "references").glob("*.md")),
        ]
        for md_file in md_files:
            content = md_file.read_text(encoding="utf-8")
            for target in extract_relative_links(content):
                path_part, _, anchor = target.partition("#")
                resolved = (md_file.parent / path_part).resolve()
                with self.subTest(source=str(md_file.relative_to(REPO_ROOT)), target=target):
                    self.assertTrue(resolved.exists(), f"Missing link target {target} in {md_file}")
                    if anchor and resolved.is_file() and resolved.suffix.lower() == ".md":
                        headings = extract_headings(resolved.read_text(encoding="utf-8"))
                        self.assertIn(
                            anchor,
                            headings,
                            f"Missing anchor #{anchor} in {resolved.relative_to(REPO_ROOT)}",
                        )

    def test_no_personal_leftovers_in_published_files(self):
        disallowed = ("Research First", "C:\\Users\\", "RaZesT")
        files_to_scan = [
            REPO_ROOT / "README.md",
            REPO_ROOT / "CHANGELOG.md",
            REPO_ROOT / "CONTRIBUTING.md",
            *sorted(SKILL_DIR.rglob("*.md")),
            *sorted(SKILL_DIR.rglob("*.yaml")),
            *sorted(SKILL_DIR.rglob("*.py")),
        ]
        for path in files_to_scan:
            text = path.read_text(encoding="utf-8")
            for term in disallowed:
                with self.subTest(file=str(path.relative_to(REPO_ROOT)), term=term):
                    self.assertNotIn(term, text)


if __name__ == "__main__":
    unittest.main()
