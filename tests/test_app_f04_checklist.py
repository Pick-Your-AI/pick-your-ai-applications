"""Offline schema check for the APP-F04 checklist and its local references."""

import json
import unittest
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parents[1]
CHECKLIST = ROOT / "research/foundations/app-f04-checklist.json"
SECTIONS = ("coverage", "discovery", "maintenance", "intake")


def unique_object(fields):
    result = {}
    for name, value in fields:
        if name in result:
            raise ValueError(f"duplicate JSON field {name!r}")
        result[name] = value
    return result


def validate_checklist(document):
    if not isinstance(document, dict) or set(document) != {"schema_version", "checks"}:
        raise ValueError("expected schema_version and checks")
    if document["schema_version"] != "1.0.0":
        raise ValueError("expected checklist schema version 1.0.0")

    sections = document["checks"]
    if not isinstance(sections, dict) or set(sections) != set(SECTIONS):
        raise ValueError("expected coverage, discovery, maintenance and intake sections")

    for section, checks in sections.items():
        if not isinstance(checks, list) or not checks:
            raise ValueError(f"{section}: expected a nonempty list of checks")
        for index, check in enumerate(checks, start=1):
            location = f"{section} check {index}"
            if not isinstance(check, dict) or set(check) != {"action", "sources"}:
                raise ValueError(f"{location}: expected action and sources")
            action = check["action"]
            if not isinstance(action, str) or not action.strip():
                raise ValueError(f"{location}: expected nonempty action text")
            sources = check["sources"]
            if not isinstance(sources, list) or not sources:
                raise ValueError(f"{location}: expected a nonempty list of sources")
            seen = set()
            for source in sources:
                if not isinstance(source, str) or not source or source != source.strip():
                    raise ValueError(f"{location}: expected a source path")
                path = PurePosixPath(source)
                if path.is_absolute() or ".." in path.parts or path.as_posix() != source:
                    raise ValueError(f"{location}: expected a repository-relative source path")
                resolved = (ROOT / path).resolve()
                if not resolved.is_relative_to(ROOT) or not resolved.is_file():
                    raise ValueError(f"{location}: source file is missing: {source!r}")
                if source in seen:
                    raise ValueError(f"{location}: duplicate source {source!r}")
                seen.add(source)


def synthetic_checklist():
    return {
        "schema_version": "1.0.0",
        "checks": {
            section: [{"action": "Check the sample.", "sources": ["README.md"]}]
            for section in SECTIONS
        },
    }


class AppF04ChecklistTests(unittest.TestCase):
    def test_repository_checklist(self):
        document = json.loads(CHECKLIST.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
        validate_checklist(document)

    def test_duplicate_json_field(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON field"):
            json.loads('{"checks": {}, "checks": {}}', object_pairs_hook=unique_object)

    def test_missing_section(self):
        document = synthetic_checklist()
        del document["checks"]["maintenance"]
        with self.assertRaisesRegex(ValueError, "maintenance and intake sections"):
            validate_checklist(document)

    def test_empty_check_group(self):
        document = synthetic_checklist()
        document["checks"]["discovery"] = []
        with self.assertRaisesRegex(ValueError, "nonempty list of checks"):
            validate_checklist(document)

    def test_empty_action(self):
        document = synthetic_checklist()
        document["checks"]["intake"][0]["action"] = "  "
        with self.assertRaisesRegex(ValueError, "nonempty action"):
            validate_checklist(document)

    def test_invalid_sources(self):
        cases = (
            ("README.md", "nonempty list of sources"),
            ([], "nonempty list of sources"),
            ([1], "expected a source path"),
            (["missing-app-f04-source.md"], "source file is missing"),
            (["README.md", "README.md"], "duplicate source"),
        )
        for sources, message in cases:
            with self.subTest(sources=sources):
                document = synthetic_checklist()
                document["checks"]["coverage"][0]["sources"] = sources
                with self.assertRaisesRegex(ValueError, message):
                    validate_checklist(document)
