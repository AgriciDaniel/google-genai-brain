#!/usr/bin/env python3
"""Pipeline invariants. Stdlib unittest — run: python -m unittest -v from repo root.

These guard the properties that make the brain navigable and correct:
disjoint namespaces, resolvable wikilinks, deterministic frontmatter, and
faithful JSON extraction.
"""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "lib"))

import brain_lib as bl  # noqa: E402
from codex_synthesize import extract_json  # noqa: E402
from lint_vault import strip_code, link_target  # noqa: E402
import render_source_pages as rsp  # noqa: E402

VOCAB = json.loads((ROOT / "scripts" / "lib" / "vocab.json").read_text())
ENTITY_DEFS = json.loads((ROOT / "scripts" / "lib" / "entity_defs.json").read_text())


class TestVocab(unittest.TestCase):
    def test_concept_entity_namespaces_disjoint(self):
        overlap = set(VOCAB["entities"]) & set(VOCAB["concepts"])
        self.assertEqual(overlap, set(), f"namespace collision: {overlap}")

    def test_every_entity_has_a_definition(self):
        missing = [e for e in VOCAB["entities"] if e not in ENTITY_DEFS]
        self.assertEqual(missing, [], f"entities without defs: {missing}")

    def test_entity_defs_have_required_keys(self):
        for name, info in ENTITY_DEFS.items():
            self.assertIn("def", info, name)
            self.assertIn("url", info, name)


class TestBrainLib(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(bl.slugify("Gemini 2.5 Flash!"), "gemini-2-5-flash")
        self.assertEqual(bl.slugify("a/b/c.ipynb"), "a-b-c-ipynb")

    def test_linkable_model(self):
        self.assertTrue(bl.linkable_model("gemini-2.5-flash"))
        self.assertTrue(bl.linkable_model("text-embedding-005"))
        self.assertFalse(bl.linkable_model("publishers/google/models/x"))
        self.assertFalse(bl.linkable_model(""))
        self.assertFalse(bl.linkable_model("a model with spaces"))

    def test_wikilink(self):
        self.assertEqual(bl.wikilink("Foo"), "[[Foo]]")
        self.assertEqual(bl.wikilink("slug", "Nice Title"), "[[slug|Nice Title]]")
        self.assertEqual(bl.wikilink("Foo", "Foo"), "[[Foo]]")

    def test_frontmatter_lists_and_quoting(self):
        fm = bl.frontmatter({"type": "x", "tags": ["a", "b"], "title": "has: colon"})
        self.assertIn("tags:\n  - a\n  - b", fm)
        self.assertIn('title: "has: colon"', fm)
        self.assertTrue(fm.startswith("---") and fm.endswith("---"))

    def test_frontmatter_empty_list(self):
        self.assertIn("tags: []", bl.frontmatter({"tags": []}))


class TestExtractJson(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(extract_json('{"a": 1}'), {"a": 1})

    def test_fenced(self):
        self.assertEqual(extract_json('```json\n{"a": 1}\n```'), {"a": 1})

    def test_with_prose(self):
        self.assertEqual(extract_json('Here:\n{"a": [1,2]}\nthanks'), {"a": [1, 2]})

    def test_trailing_comma_recovery(self):
        self.assertEqual(extract_json('{"a": 1,}'), {"a": 1})

    def test_garbage(self):
        self.assertIsNone(extract_json("no json here"))


class TestLint(unittest.TestCase):
    def test_strip_code_fenced(self):
        text = "real [[Link]]\n```python\nx = a[[0]][[1]]\n```\n"
        stripped = strip_code(text)
        self.assertIn("[[Link]]", stripped)
        self.assertNotIn("[[0]]", stripped)

    def test_strip_inline_code(self):
        self.assertNotIn("[[x]]", strip_code("text `arr[[x]]` more"))

    def test_link_target_strips_alias_and_anchor(self):
        self.assertEqual(link_target("Foo|Bar"), "Foo")
        self.assertEqual(link_target("Foo#Heading"), "Foo")
        self.assertEqual(link_target("Foo^block"), "Foo")


class TestRender(unittest.TestCase):
    SAMPLE = {
        "rel_path": "gemini/getting-started/intro.ipynb", "area": "gemini",
        "area_label": "Gemini", "title": "Intro", "slug": "gemini-getting-started-intro",
        "url": "https://example/intro.ipynb", "source_sha1": "abc",
        "one_liner": "Intro to Gemini.", "summary": "Teaches the basics.",
        "models": ["gemini-2.5-flash", "publishers/google/models/x"],
        "apis": ["Vertex AI"], "sdks": ["google-genai"],
        "key_code_patterns": [{"label": "Call", "snippet": "client.generate()", "note": "core"}],
        "when_to_use": "Day one.", "gotchas": ["Needs auth."],
        "best_practices": ["Use the SDK."],
        "concepts": ["Getting Started"], "entities": ["Vertex AI", "Agent Engine"],
        "difficulty": "intro", "domain": "",
    }

    def test_render_has_frontmatter_and_sections(self):
        page = rsp.render(self.SAMPLE)
        self.assertTrue(page.startswith("---"))
        for section in ["# Intro", "## Summary", "## Best practices", "## Related"]:
            self.assertIn(section, page)

    def test_render_links_clean_model_not_messy(self):
        page = rsp.render(self.SAMPLE)
        self.assertIn("[[gemini-2.5-flash]]", page)
        self.assertIn("`publishers/google/models/x`", page)

    def test_render_drops_collision_entity(self):
        # "Agent Engine" is a concept, not an entity -> must not appear as entity link.
        page = rsp.render(self.SAMPLE)
        related = page.split("## Related", 1)[1]
        self.assertIn("[[Vertex AI]]", related)
        self.assertNotIn("[[Agent Engine]]", related)


if __name__ == "__main__":
    unittest.main()
