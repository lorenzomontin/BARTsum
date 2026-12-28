"""Tests for the Gepe55o data-preparation slice (stdlib unittest only)."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from bartsum.data import (  # noqa: E402
    LICENSE,
    SEED,
    SOURCE,
    assign_splits,
    load_gepe55o,
    normalize_dialogue_text,
    prepare_dataset,
    remove_duplicates,
)


def make_record(dialogue_id, texts, satisfaction="satisfied", outcome="resolved",
                quality_score=5):
    """texts: list of (role, text) with source roles client/agent."""
    return {
        "dialogue_id": dialogue_id,
        "messages": [{"role": role, "text": text} for role, text in texts],
        "generation_spec": {"outcome": outcome},
        "ground_truth": {"satisfaction": satisfaction, "quality_score": quality_score},
    }


def write_jsonl(path, records):
    with open(path, "w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record) + "\n")


def fixture_records():
    """40 dialogues: 4 satisfaction labels x 10, one exact duplicate pair."""
    records = []
    labels = ["satisfied", "neutral", "unsatisfied"]
    for i in range(39):
        label = labels[i % 3]
        outcome = "resolved" if i % 2 == 0 else "unresolved"
        records.append(
            make_record(
                f"dlg_{i:03d}",
                [("client", f"Customer text {i}."), ("agent", f"Agent reply {i}.")],
                satisfaction=label,
                outcome=outcome,
                quality_score=(i % 5) + 1,
            )
        )
    # Exact duplicate of dlg_000 with different casing/whitespace: must be removed.
    records.append(
        make_record(
            "dlg_999",
            [("client", "  CUSTOMER TEXT 0. "), ("agent", "agent   reply 0.")],
            satisfaction="satisfied",
            outcome="resolved",
            quality_score=1,
        )
    )
    return records


class LoaderTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raw_path = Path(self.tmp.name) / "train.jsonl"
        write_jsonl(self.raw_path, fixture_records())
        self.dialogues = load_gepe55o(self.raw_path)

    def tearDown(self):
        self.tmp.cleanup()

    def test_role_client_mapped_to_customer(self):
        roles = {t["role"] for d in self.dialogues for t in d.turns}
        self.assertEqual(roles, {"customer", "agent"})

    def test_satisfaction_from_ground_truth(self):
        by_id = {d.dialogue_id: d for d in self.dialogues}
        self.assertEqual(by_id["dlg_000"].satisfaction_label, "satisfied")
        self.assertEqual(by_id["dlg_001"].satisfaction_label, "neutral")

    def test_resolution_status_from_generation_spec_outcome(self):
        by_id = {d.dialogue_id: d for d in self.dialogues}
        self.assertEqual(by_id["dlg_000"].resolution_status, "resolved")
        self.assertEqual(by_id["dlg_001"].resolution_status, "unresolved")

    def test_quality_score_kept_separate_from_satisfaction(self):
        by_id = {d.dialogue_id: d for d in self.dialogues}
        dlg = by_id["dlg_000"]
        self.assertEqual(dlg.quality_score, 1)
        self.assertEqual(dlg.satisfaction_label, "satisfied")
        self.assertNotEqual(dlg.quality_score, dlg.satisfaction_label)
        # quality_score must never be copied into a satisfaction_score field
        self.assertFalse(hasattr(dlg, "satisfaction_score"))

    def test_customer_text_and_full_dialogue_text(self):
        dlg = self.dialogues[0]
        self.assertIn("Customer text 0.", dlg.customer_text)
        self.assertNotIn("Agent reply 0.", dlg.customer_text)
        self.assertIn("Customer: Customer text 0.", dlg.full_dialogue_text)
        self.assertIn("Agent: Agent reply 0.", dlg.full_dialogue_text)

    def test_source_and_license(self):
        for dlg in self.dialogues:
            self.assertEqual(dlg.source, SOURCE)
            self.assertEqual(dlg.license, LICENSE)


class DuplicateTests(unittest.TestCase):
    def test_exact_normalized_duplicates_removed(self):
        with tempfile.TemporaryDirectory() as tmp:
            raw_path = Path(tmp) / "train.jsonl"
            write_jsonl(raw_path, fixture_records())
            dialogues = load_gepe55o(raw_path)
        kept, removed_ids = remove_duplicates(dialogues)
        self.assertEqual(len(dialogues), 40)
        self.assertEqual(len(kept), 39)
        self.assertEqual(removed_ids, ["dlg_999"])
        # first occurrence kept
        self.assertIn("dlg_000", {d.dialogue_id for d in kept})
        self.assertNotIn("dlg_999", {d.dialogue_id for d in kept})

    def test_normalize_dialogue_text_is_case_and_whitespace_insensitive(self):
        a = normalize_dialogue_text([{"role": "customer", "text": "Hello  World"}])
        b = normalize_dialogue_text([{"role": "customer", "text": "  hello\tworld "}])
        self.assertEqual(a, b)


class SplitTests(unittest.TestCase):
    def setUp(self):
        with tempfile.TemporaryDirectory() as tmp:
            raw_path = Path(tmp) / "train.jsonl"
            write_jsonl(raw_path, fixture_records())
            dialogues = load_gepe55o(raw_path)
        self.kept, _ = remove_duplicates(dialogues)

    def test_deterministic_same_seed_same_split(self):
        first = [d.dialogue_id for d in assign_splits([type(d)(**d.__dict__) for d in self.kept])]
        second = [d.dialogue_id for d in assign_splits([type(d)(**d.__dict__) for d in self.kept])]
        split_first = {d.dialogue_id: d.split for d in assign_splits([type(d)(**d.__dict__) for d in self.kept])}
        split_second = {d.dialogue_id: d.split for d in assign_splits([type(d)(**d.__dict__) for d in self.kept])}
        self.assertEqual(first, second)
        self.assertEqual(split_first, split_second)

    def test_split_by_complete_dialogue_and_disjoint(self):
        assign_splits(self.kept)
        splits = {}
        for dlg in self.kept:
            splits.setdefault(dlg.dialogue_id, dlg.split)
            self.assertEqual(splits[dlg.dialogue_id], dlg.split)  # one split per dialogue
        ids = {d.dialogue_id for d in self.kept}
        train = {d.dialogue_id for d in self.kept if d.split == "train"}
        val = {d.dialogue_id for d in self.kept if d.split == "val"}
        test = {d.dialogue_id for d in self.kept if d.split == "test"}
        self.assertEqual(train | val | test, ids)
        self.assertFalse(train & val)
        self.assertFalse(train & test)
        self.assertFalse(val & test)

    def test_ratios_and_stratification(self):
        assign_splits(self.kept)
        counts = {}
        for dlg in self.kept:
            counts.setdefault(dlg.split, {}).setdefault(dlg.satisfaction_label, 0)
            counts[dlg.split][dlg.satisfaction_label] += 1
        total = len(self.kept)
        for split, expected in (("train", 0.70), ("val", 0.15), ("test", 0.15)):
            split_total = sum(counts[split].values())
            # small per-label groups make 70/15/15 approximate; allow slack
            self.assertAlmostEqual(split_total / total, expected, delta=0.2)
            # every satisfaction label represented in every split
            for label in ("satisfied", "neutral", "unsatisfied"):
                self.assertIn(label, counts[split])
        # exact per-label stratified counts: test/val get int(n_label * 0.15)
        for label in ("satisfied", "neutral", "unsatisfied"):
            n_label = sum(1 for d in self.kept if d.satisfaction_label == label)
            self.assertEqual(counts["test"][label], int(n_label * 0.15))
            self.assertEqual(counts["val"][label], int(n_label * 0.15))

    def test_seed_constant_is_42(self):
        self.assertEqual(SEED, 42)


class PrepareDatasetTests(unittest.TestCase):
    def test_end_to_end_outputs_and_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            raw_path = Path(tmp) / "train.jsonl"
            out_dir = Path(tmp) / "processed"
            write_jsonl(raw_path, fixture_records())
            manifest = prepare_dataset(raw_path, out_dir)

            for split in ("train", "val", "test"):
                self.assertTrue((out_dir / f"{split}.jsonl").exists())
            self.assertTrue((out_dir / "manifest.json").exists())

            self.assertEqual(manifest["raw_records"], 40)
            self.assertEqual(manifest["kept_records"], 39)
            self.assertEqual(manifest["removed_duplicate_ids"], ["dlg_999"])
            self.assertEqual(manifest["seed"], 42)
            self.assertEqual(manifest["split_ratios"], {"train": 0.70, "val": 0.15, "test": 0.15})
            self.assertEqual(manifest["source"], SOURCE)
            self.assertEqual(manifest["license"], LICENSE)
            self.assertIn("synthetic", manifest["labels_note"])

            split_totals = {
                split: manifest["splits"][split]["total"] for split in ("train", "val", "test")
            }
            self.assertEqual(sum(split_totals.values()), 39)

            # written files match manifest and contain full dialogues
            written = {}
            for split in ("train", "val", "test"):
                with open(out_dir / f"{split}.jsonl", encoding="utf-8") as f:
                    for line in f:
                        rec = json.loads(line)
                        written[rec["dialogue_id"]] = rec
            self.assertEqual(len(written), 39)
            self.assertNotIn("dlg_999", written)
            # each record's split field matches the file it was written to
            for split in ("train", "val", "test"):
                with open(out_dir / f"{split}.jsonl", encoding="utf-8") as f:
                    for line in f:
                        self.assertEqual(json.loads(line)["split"], split)
            self.assertEqual(len(written["dlg_000"]["turns"]), 2)

    def test_rerun_is_byte_identical(self):
        with tempfile.TemporaryDirectory() as tmp:
            raw_path = Path(tmp) / "train.jsonl"
            write_jsonl(raw_path, fixture_records())
            out1 = Path(tmp) / "out1"
            out2 = Path(tmp) / "out2"
            prepare_dataset(raw_path, out1)
            prepare_dataset(raw_path, out2)
            for name in ("train.jsonl", "val.jsonl", "test.jsonl", "manifest.json"):
                self.assertEqual(
                    (out1 / name).read_bytes(), (out2 / name).read_bytes(), name
                )


if __name__ == "__main__":
    unittest.main()
