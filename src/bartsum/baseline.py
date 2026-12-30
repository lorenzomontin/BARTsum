"""Zero-shot facebook/bart-large-cnn baseline on a seeded sample of train dialogues.

Pure functions (sample selection, config, rendering) are importable without
torch/transformers so stdlib tests run on the system python3. Model loading
and summarization import torch/transformers lazily inside functions.
"""

import argparse
import json
import random
from datetime import datetime, timezone
from pathlib import Path


def load_split_records(path, split):
    """Load records from a processed split JSONL file, keeping only the
    requested split."""
    records = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rec = json.loads(line)
                if rec.get("split") == split:
                    records.append(rec)
    return records


def load_train_sample(path, n=20, seed=42):
    """Deterministic seeded sample of n dialogues from the train split only.

    Returns (records, selected_ids). Never touches val or test files.
    """
    records = load_split_records(path, "train")
    rng = random.Random(seed)
    selected = rng.sample(records, min(n, len(records)))
    return selected, [r["dialogue_id"] for r in selected]


def load_config(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def render_review_template(entries):
    """Pre-filled manual review template. Gold labels are deliberately NOT
    included; they are only written by reveal_gold() after review."""
    parts = [
        "# Zero-shot BART baseline - manual review template",
        "",
        "Fill in the five review fields per dialogue. Gold satisfaction labels",
        "are hidden until the review is complete (see review_filled.md).",
        "",
    ]
    for entry in entries:
        parts.extend(
            [
                f"## {entry['dialogue_id']}",
                "",
                "**Original dialogue:**",
                "",
                entry["full_dialogue_text"],
                "",
                "**Generated summary:**",
                "",
                entry["summary"],
                "",
                "### Review",
                "",
                "- Issue:",
                "- Outcome:",
                "- Satisfaction signal:",
                "- Unsupported information:",
                "- Omissions:",
                "",
            ]
        )
    return "\n".join(parts)


def reveal_gold(template_text, outputs):
    """Append the gold satisfaction label to each dialogue section of the
    review template, producing the post-review comparison file."""
    gold = {o["dialogue_id"]: o["satisfaction_label"] for o in outputs}
    lines = template_text.splitlines()
    out = []
    for line in lines:
        out.append(line)
        if line.startswith("## "):
            dialogue_id = line[3:].strip()
            if dialogue_id in gold:
                out.append("")
                out.append(
                    f"- Gold satisfaction label (revealed after review): "
                    f"**{gold[dialogue_id]}**"
                )
    return "\n".join(out) + "\n"


def _package_version(name):
    from importlib.metadata import version

    return version(name)


def summarize_dialogues(dialogues, config):
    """Run zero-shot summarization. Imports torch/transformers lazily."""
    import torch
    from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

    model_name = config["model"]
    revision = config["revision"]
    device = torch.device(config.get("device", "cpu"))

    tokenizer = AutoTokenizer.from_pretrained(model_name, revision=revision)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name, revision=revision)
    model.to(device)
    model.eval()

    gen = dict(config["generation"])
    results = []
    with torch.no_grad():
        for dlg in dialogues:
            inputs = tokenizer(
                dlg["full_dialogue_text"],
                return_tensors="pt",
                truncation=True,
                max_length=1024,
            ).to(device)
            ids = model.generate(**inputs, **gen)
            summary = tokenizer.decode(ids[0], skip_special_tokens=True)
            results.append(
                {
                    "dialogue_id": dlg["dialogue_id"],
                    "full_dialogue_text": dlg["full_dialogue_text"],
                    "summary": summary,
                    "satisfaction_label": dlg["satisfaction_label"],
                    "resolution_status": dlg["resolution_status"],
                }
            )
    actual_revision = getattr(model.config, "_commit_hash", None) or revision
    versions = {
        "torch": torch.__version__,
        "transformers": _package_version("transformers"),
        "huggingface_hub": _package_version("huggingface_hub"),
    }
    return results, actual_revision, versions, str(device)


def run_baseline(config, input_path, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    selected, ids = load_train_sample(
        input_path, n=config["n_dialogues"], seed=config["seed"]
    )
    outputs, actual_revision, versions, device = summarize_dialogues(selected, config)

    with open(out_dir / "outputs.jsonl", "w", encoding="utf-8") as f:
        for o in outputs:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")
    with open(out_dir / "sample_ids.json", "w", encoding="utf-8") as f:
        json.dump(ids, f, indent=2)
    with open(out_dir / "review_template.md", "w", encoding="utf-8") as f:
        f.write(render_review_template(outputs))

    manifest = {
        "model": config["model"],
        "pinned_revision": config["revision"],
        "actual_revision": actual_revision,
        "revision_match": actual_revision == config["revision"],
        "device": device,
        "generation": config["generation"],
        "seed": config["seed"],
        "n_dialogues": config["n_dialogues"],
        "split": config["split"],
        "input": str(input_path),
        "output_count": len(outputs),
        "package_versions": versions,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }
    with open(out_dir / "manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    return manifest


def run_reveal_gold(out_dir):
    out_dir = Path(out_dir)
    with open(out_dir / "review_template.md", encoding="utf-8") as f:
        template = f.read()
    with open(out_dir / "outputs.jsonl", encoding="utf-8") as f:
        outputs = [json.loads(line) for line in f if line.strip()]
    filled = reveal_gold(template, outputs)
    with open(out_dir / "review_filled.md", "w", encoding="utf-8") as f:
        f.write(filled)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="eval/baseline/config.json")
    parser.add_argument("--input", default="data/processed/train.jsonl")
    parser.add_argument("--out", default="eval/baseline")
    parser.add_argument(
        "--reveal-gold",
        action="store_true",
        help="append gold labels to the review template (after manual review)",
    )
    args = parser.parse_args(argv)

    config = load_config(args.config)
    if args.reveal_gold:
        run_reveal_gold(args.out)
    else:
        manifest = run_baseline(config, args.input, args.out)
        print(json.dumps({k: manifest[k] for k in (
            "model", "pinned_revision", "actual_revision", "revision_match",
            "device", "output_count")}, indent=2))


if __name__ == "__main__":
    main()
