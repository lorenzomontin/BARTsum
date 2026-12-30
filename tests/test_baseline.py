"""Stdlib-only tests for the zero-shot baseline slice (no torch needed)."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from bartsum.baseline import (  # noqa: E402
    load_config,
    load_train_sample,
    render_review_template,
    reveal_gold,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
PINNED_SHA = "37f520fa929c961707657b28798b30c003dd100b"


def make_record(dialogue_id, split="train", label="satisfied"):
    return {
        "dialogue_id": dialogue_id,
        "turns": [{"role": "customer", "text": f"Text of {dialogue_id}"}],
        "customer_text": f"Text of {dialogue_id}",
        "full_dialogue_text": f"Customer: Text of {dialogue_id}",
        "satisfaction_label": label,
        "resolution_status": "resolved",
        "quality_score": 5,
        "split": split,
        "source": "Gepe55o/customer-support-dialogues",
        "license": "MIT",
    }


def write_jsonl(path, records):
    with open(path, "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r) + "\n")


class SampleTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.train = base / "train.jsonl"
        self.val = base / "val.jsonl"
        self.test = base / "test.jsonl"
        write_jsonl(self.train, [make_record(f"dlg_t{i:03d}") for i in range(30)])
        write_jsonl(self.val, [make_record(f"dlg_v{i:03d}", split="val") for i in range(5)])
        write_jsonl(self.test, [make_record(f"dlg_s{i:03d}", split="test") for i in range(5)])

    def tearDown(self):
        self.tmp.cleanup()

    def test_sample_size_and_determinism(self):
        _, ids1 = load_train_sample(self.train, n=20, seed=42)
        _, ids2 = load_train_sample(self.train, n=20, seed=42)
        self.assertEqual(len(ids1), 20)
        self.assertEqual(ids1, ids2)
        self.assertEqual(len(set(ids1)), 20)

    def test_sample_is_train_only_and_disjoint_from_val_test(self):
        _, ids = load_train_sample(self.train, n=20, seed=42)
        train_ids = {f"dlg_t{i:03d}" for i in range(30)}
        other_ids = set()
        for path in (self.val, self.test):
            with open(path, encoding="utf-8") as f:
                other_ids.update(json.loads(l)["dialogue_id"] for l in f if l.strip())
        self.assertTrue(set(ids) <= train_ids)
        self.assertFalse(set(ids) & other_ids)

    def test_sample_ignores_non_train_records_in_file(self):
        mixed = self.train.parent / "mixed.jsonl"
        write_jsonl(mixed, [make_record("dlg_x", split="test")] +
                    [make_record(f"dlg_t{i:03d}") for i in range(30)])
        _, ids = load_train_sample(mixed, n=20, seed=42)
        self.assertNotIn("dlg_x", ids)


class ConfigTests(unittest.TestCase):
    def test_pinned_revision_and_required_fields(self):
        config = load_config(REPO_ROOT / "eval" / "baseline" / "config.json")
        self.assertEqual(config["revision"], PINNED_SHA)
        self.assertEqual(config["model"], "facebook/bart-large-cnn")
        self.assertEqual(config["n_dialogues"], 20)
        self.assertEqual(config["seed"], 42)
        self.assertEqual(config["split"], "train")
        for key in ("max_length", "min_length", "num_beams"):
            self.assertIn(key, config["generation"])
        self.assertIn(config["device"], ("cpu", "cuda"))


class ReviewTemplateTests(unittest.TestCase):
    def setUp(self):
        self.entries = [
            {
                "dialogue_id": "dlg_000",
                "full_dialogue_text": "Customer: hello",
                "summary": "A greeting.",
                "satisfaction_label": "satisfied",
            }
        ]

    def test_template_prefilled_without_gold(self):
        text = render_review_template(self.entries)
        self.assertIn("## dlg_000", text)
        self.assertIn("Customer: hello", text)
        self.assertIn("A greeting.", text)
        for field in ("Issue:", "Outcome:", "Satisfaction signal:",
                      "Unsupported information:", "Omissions:"):
            self.assertIn(f"- {field}", text)
        # gold label must not leak into the pre-review template
        self.assertNotIn("satisfied", text)

    def test_reveal_gold_appends_label(self):
        text = render_review_template(self.entries)
        filled = reveal_gold(text, self.entries)
        self.assertIn("**satisfied**", filled)
        self.assertNotIn("**satisfied**", text)


if __name__ == "__main__":
    unittest.main()
