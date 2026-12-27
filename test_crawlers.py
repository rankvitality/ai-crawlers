import csv
import json
import re
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(name):
    with open(ROOT / name, encoding="utf-8") as f:
        return json.load(f)


def matches_type(value, kind):
    return {
        "array": isinstance(value, list),
        "object": isinstance(value, dict),
        "string": isinstance(value, str),
        "boolean": isinstance(value, bool),
        "null": value is None,
    }[kind]


def validate(value, schema, path="$"):
    """Check the subset of JSON Schema keywords used by crawlers.schema.json."""
    errors = []
    if "type" in schema:
        kinds = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        if not any(matches_type(value, k) for k in kinds):
            return [f"{path}: expected {kinds}, got {type(value).__name__}"]
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: unexpected value {value!r}")
    if isinstance(value, str):
        if len(value) < schema.get("minLength", 0):
            errors.append(f"{path}: too short")
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errors.append(f"{path}: does not match {schema['pattern']}")
        if schema.get("format") == "date":
            try:
                date.fromisoformat(value)
            except ValueError:
                errors.append(f"{path}: invalid date")
        if schema.get("format") == "uri" and not re.fullmatch(r"https://[A-Za-z0-9.-]+(/\S*)?", value):
            errors.append(f"{path}: invalid HTTPS URL")
    if isinstance(value, list):
        if len(value) < schema.get("minItems", 0):
            errors.append(f"{path}: too few items")
        if schema.get("uniqueItems"):
            encoded = [json.dumps(v, sort_keys=True) for v in value]
            if len(encoded) != len(set(encoded)):
                errors.append(f"{path}: duplicate items")
        if "items" in schema:
            for i, item in enumerate(value):
                errors.extend(validate(item, schema["items"], f"{path}[{i}]"))
    if isinstance(value, dict):
        props = schema.get("properties", {})
        for key in schema.get("required", []):
            if key not in value:
                errors.append(f"{path}: missing {key}")
        for key, item in value.items():
            if key in props:
                errors.extend(validate(item, props[key], f"{path}.{key}"))
            elif schema.get("additionalProperties") is False:
                errors.append(f"{path}: unexpected field {key}")
    return errors


class CrawlerDataTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load("crawlers.json")
        cls.schema = load("crawlers.schema.json")

    def test_schema(self):
        self.assertEqual(validate(self.data, self.schema), [])

    def test_unique_tokens(self):
        for field in ("name", "robots_token"):
            values = [c[field].lower() for c in self.data]
            self.assertEqual(len(values), len(set(values)), field)

    def test_user_agents_contain_token(self):
        for c in self.data:
            if c["user_agent"] is not None:
                self.assertIn(c["robots_token"].lower(), c["user_agent"].lower(), c["name"])

    def test_csv_matches_json(self):
        with open(ROOT / "crawlers.csv", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
            self.assertEqual(reader.fieldnames, self.schema["items"]["required"])
        expected = [
            {k: "" if v is None else str(v).lower() if isinstance(v, bool) else v
             for k, v in c.items()}
            for c in self.data
        ]
        self.assertEqual(rows, expected)

    def test_readme_matches_json(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        labels = {True: "Yes", False: "No", None: "Unclear"}
        rows = [line for line in readme.splitlines() if line.startswith("| ") and "](https://" in line]
        expected = [
            f"| {c['name']} | {c['operator']} | `{c['robots_token']}` | {c['purpose']} | "
            f"{labels[c['respects_robots_txt']]} | [{c['operator']} docs]({c['source_url']}) |"
            for c in self.data
        ]
        self.assertEqual(rows, expected)

    def test_invalid_entry_is_rejected(self):
        bad = dict(self.data[0])
        bad["respects_robots_txt"] = "yes"
        bad["source_url"] = "http://example.com"
        bad["last_verified"] = "2026-02-30"
        self.assertEqual(len(validate([bad], self.schema)), 4)


if __name__ == "__main__":
    unittest.main()
