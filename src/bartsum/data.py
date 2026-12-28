"""Gepe55o customer-support-dialogue data preparation.

Stdlib-only pipeline: load raw JSONL, normalize to one schema, remove exact
normalized duplicate dialogues, assign deterministic satisfaction-stratified
splits, and write a manifest. Labels are synthetic specification labels, not
human annotations or observed CSAT.
"""

import json
import random
import re
from dataclasses import asdict, dataclass
from pathlib import Path

SOURCE = "Gepe55o/customer-support-dialogues"
LICENSE = "MIT"
SEED = 42
SPLIT_RATIOS = {"train": 0.70, "val": 0.15, "test": 0.15}

ROLE_MAP = {"client": "customer", "agent": "agent"}

_WHITESPACE_RE = re.compile(r"\s+")


@dataclass
class Dialogue:
    dialogue_id: str
    turns: list  # [{role: customer|agent, text}]
    customer_text: str
    full_dialogue_text: str
    satisfaction_label: str  # from ground_truth.satisfaction (synthetic label)
    resolution_status: str  # from generation_spec.outcome
    quality_score: int  # from ground_truth.quality_score, kept separate
    split: str = ""
    source: str = SOURCE
    license: str = LICENSE


def normalize_text(text: str) -> str:
    """Lowercase and collapse all whitespace runs to single spaces."""
    return _WHITESPACE_RE.sub(" ", text.strip().lower())


def normalize_dialogue_text(turns: list) -> str:
    """Canonical text used for exact-duplicate detection."""
    return "\n".join(
        f"{turn['role']}: {normalize_text(turn['text'])}" for turn in turns
    )


def render_full_dialogue_text(turns: list) -> str:
    """Human-readable transcript with normalized roles."""
    return "\n".join(f"{turn['role'].capitalize()}: {turn['text']}" for turn in turns)


def load_gepe55o(path) -> list:
    """Load raw Gepe55o JSONL into normalized Dialogue records (no split yet)."""
    dialogues = []
    with open(path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            record = json.loads(line)
            turns = [
                {"role": ROLE_MAP[msg["role"]], "text": msg["text"]}
                for msg in record["messages"]
            ]
            dialogues.append(
                Dialogue(
                    dialogue_id=record["dialogue_id"],
                    turns=turns,
                    customer_text="\n".join(
                        t["text"] for t in turns if t["role"] == "customer"
                    ),
                    full_dialogue_text=render_full_dialogue_text(turns),
                    satisfaction_label=record["ground_truth"]["satisfaction"],
                    resolution_status=record["generation_spec"]["outcome"],
                    quality_score=record["ground_truth"]["quality_score"],
                )
            )
    return dialogues


def remove_duplicates(dialogues: list):
    """Drop exact normalized duplicate dialogue text, keeping the first
    occurrence. Returns (kept_dialogues, removed_ids)."""
    seen = set()
    kept = []
    removed_ids = []
    for dlg in dialogues:
        key = normalize_dialogue_text(dlg.turns)
        if key in seen:
            removed_ids.append(dlg.dialogue_id)
        else:
            seen.add(key)
            kept.append(dlg)
    return kept, removed_ids


def assign_splits(
    dialogues: list, seed: int = SEED, ratios: dict = SPLIT_RATIOS
) -> list:
    """Deterministic satisfaction-stratified train/val/test split.

    Splits by complete dialogue. Uses random.Random(seed) so the same input
    always produces the same assignment.
    """
    rng = random.Random(seed)
    by_label = {}
    for dlg in dialogues:
        by_label.setdefault(dlg.satisfaction_label, []).append(dlg)

    for label in sorted(by_label):
        rng.shuffle(by_label[label])

    for label in sorted(by_label):
        group = by_label[label]
        n = len(group)
        n_test = int(n * ratios["test"])
        n_val = int(n * ratios["val"])
        n_train = n - n_val - n_test
        for i, dlg in enumerate(group):
            if i < n_train:
                dlg.split = "train"
            elif i < n_train + n_val:
                dlg.split = "val"
            else:
                dlg.split = "test"
    return dialogues


def _split_counts(dialogues: list) -> dict:
    counts = {split: {} for split in SPLIT_RATIOS}
    for dlg in dialogues:
        counts[dlg.split][dlg.satisfaction_label] = (
            counts[dlg.split].get(dlg.satisfaction_label, 0) + 1
        )
    return {
        split: {"total": sum(labels.values()), "by_satisfaction": labels}
        for split, labels in counts.items()
    }


def prepare_dataset(raw_path, out_dir) -> dict:
    """Run the full pipeline and write split JSONL files plus a manifest."""
    raw_path = Path(raw_path)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    raw_dialogues = load_gepe55o(raw_path)
    kept, removed_ids = remove_duplicates(raw_dialogues)
    assign_splits(kept)

    for split in SPLIT_RATIOS:
        split_path = out_dir / f"{split}.jsonl"
        with open(split_path, "w", encoding="utf-8") as f:
            for dlg in kept:
                if dlg.split == split:
                    f.write(json.dumps(asdict(dlg), ensure_ascii=False) + "\n")

    manifest = {
        "source": SOURCE,
        "license": LICENSE,
        "labels_note": (
            "Labels are synthetic specification labels, not human "
            "annotations or observed CSAT."
        ),
        "seed": SEED,
        "split_ratios": SPLIT_RATIOS,
        "raw_records": len(raw_dialogues),
        "kept_records": len(kept),
        "removed_duplicate_ids": removed_ids,
        "splits": _split_counts(kept),
    }
    with open(out_dir / "manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    return manifest
