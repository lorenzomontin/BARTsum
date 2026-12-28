# BARTsum v2 Implementation Plan

## 1. Project summary

**Working title:** BARTsum v2: CSAT-Preserving Support Summarizer

**Business problem:** Support reviewers may need to read long customer-service dialogues to understand the issue, the outcome, and the customer's satisfaction. This takes time and makes consistent review difficult.

**Proposed solution:** Turn a support dialogue into a short brief containing a summary, customer sentiment, satisfaction-risk indicator, and supporting evidence. A human reviewer remains responsible for the final assessment.

**Core question:** Does the generated summary preserve enough of the full dialogue's satisfaction signal to support a useful review?

**Portfolio positioning:** A junior Forward Deployed Engineer project showing problem framing, rapid prototyping, model evaluation, API integration, cloud deployment, cost awareness, and iteration based on user feedback.

### One-sentence pitch

> BARTsum v2 converts customer-support dialogues into short review briefs and measures whether those briefs retain the satisfaction signal of the original conversations.

## 2. What changes from BARTsum v1

### BARTsum v1

- Input: CNN/DailyMail news articles.
- Method: sentiment-conditioned BART fine-tuning.
- Output: a news summary.
- Evaluation: ROUGE and sentiment alignment.
- Delivery: notebooks and training scripts.
- Main limitation: only 10 test articles and no customer-service validation.

### BARTsum v2

- Input: customer-support dialogues.
- Method: start with the existing BART model as a zero-shot baseline; fine-tune only if the baseline loses important information.
- Output: a structured support-review brief.
- Evaluation: full dialogue versus summary on the same satisfaction labels, plus human critical-information checks.
- Delivery: FastAPI, a small user interface, tests, Docker, and a GCP Cloud Run smoke test.
- Business constraint: decision support only, not a replacement for CSAT surveys or human review.

## 3. Scope

### Included in the MVP

- One support-dialogue domain.
- One fixed, held-out evaluation set.
- One existing BART baseline.
- One full-dialogue comparison baseline.
- A summary, sentiment, satisfaction-risk label, and evidence quote.
- A small human evaluation of critical-information retention.
- A reproducible evaluation script.
- A FastAPI endpoint and simple demo interface.
- Docker and a Cloud Run deployment test.
- Latency, memory, cold-start, and estimated cost measurements.
- A README explaining the problem, results, limitations, and next iteration.

### Explicitly out of scope for the MVP

- Replacing real CSAT surveys.
- Fully automated escalation or customer-service decisions.
- Real customer data or unredacted PII.
- Large QLoRA training runs.
- Real-time multi-user production throughput.
- A complex ticket-routing platform.
- A database, authentication system, or large web application.
- Claims of production readiness or proven time savings without user measurements.

## 4. Target user and workflow

### Target user

A support team lead, quality-assurance reviewer, or customer-experience analyst who needs to understand customer conversations quickly.

### User workflow

1. The reviewer pastes a support dialogue or selects a curated example.
2. The application generates a short review brief.
3. The reviewer checks the summary, satisfaction-risk indicator, and evidence quote.
4. The reviewer confirms or corrects the assessment.
5. The reviewer records whether the brief was useful and what information was missing.
6. Use that feedback for one documented iteration.

### Minimum review-brief fields

```json
{
  "summary": "The customer reported a duplicate charge. The agent investigated and confirmed a refund.",
  "customer_sentiment": "negative_to_positive",
  "satisfaction_risk": "low",
  "evidence_quote": "Thanks for sorting this out so quickly.",
  "resolution_status": "resolved",
  "model_version": "bart-baseline-v0"
}
```

`satisfaction_risk` must be presented as an estimate, not as an observed CSAT score. If it is rule-based, label it as a heuristic in the README and interface.

## 5. Data plan

### Step 5.1 Request the primary dataset now

Request access to [DCH-2](https://dialeval-2.github.io/DCH-2/) immediately because approval may take time.

Why it fits:

- 4,390 customer-helpdesk dialogues collected from Weibo.
- Manually translated English versions.
- Annotations from 19 annotators.
- S-score for satisfaction with the dialogue, on a scale from -2 to +2.
- A-score for task accomplishment and E-score for dialogue effectiveness.

Important constraints:

- Access requires a user-agreement form.
- Dialogues are restricted to noncommercial research and educational use.
- Do not commit raw DCH-2 dialogues to a public repository.
- The S-score is an annotator judgment, not an actual post-conversation CSAT survey response.
- Reference summaries are not supplied, so ROUGE is optional unless you create independent references.

Read the [DCH-2 terms](https://dialeval-2.github.io/DCH-2/terms.html) before applying or publishing derived material. Ask the organizers if publication of summaries or derived evaluation data is unclear.

### Step 5.2 Use a synthetic dataset for pipeline development while waiting

Use [Gepe55o/customer-support-dialogues](https://huggingface.co/datasets/Gepe55o/customer-support-dialogues) to test the code.

It contains 495 synthetic English support dialogues with satisfaction and quality labels, and its dataset card lists an MIT license.

Limitations:

- Small and synthetic.
- Satisfaction labels were designed into the generated scenarios.
- Useful for debugging the pipeline, not for proving a real-world relationship between sentiment and CSAT.

### Step 5.3 Do not substitute these datasets silently

- DialogSum contains dialogues and summaries, but not linked CSAT labels.
- Amazon Reviews contains review text and ratings, not support dialogues or resolution labels.
- [customer-support-csat](https://hf.co/datasets/sharmila122125/customer-support-csat) contains customer remarks and CSAT scores, but not complete customer-agent dialogues. Use it only if you deliberately change the project to feedback-remark summarization.

### Step 5.4 Create a normalized internal schema

Convert the selected dataset into one consistent format:

```text
dialogue_id
turns: [{role, text}]
customer_text
full_dialogue_text
satisfaction_score
satisfaction_label
resolution_status
reference_summary (optional)
split
source
license
```

### Step 5.5 Prevent leakage

- Split by complete dialogue, never by individual turn.
- Keep a fixed test set untouched during model and prompt selection.
- Preserve provided DCH-2 splits where practical; carve validation data from training data if needed.
- For Gepe55o, create deterministic train/validation/test splits with a fixed random seed and stratify by satisfaction label where possible.
- Fit any sentiment-to-CSAT mapping on training data only.
- Record dataset version, source, license, preprocessing, and split sizes in `data/README.md`.

## 6. Phase 1: Build the smallest useful baseline

**Goal:** Answer the core question without fine-tuning first.

### Tasks

1. Preserve the v1 work with a Git tag or branch such as `v1-news-experiment`.
2. Locate the existing fine-tuned checkpoint. If it is unavailable, use `facebook/bart-large-cnn` zero-shot and document that choice.
3. Write a dataset loader for the normalized schema.
4. Generate summaries for a small sample of 20 dialogues.
5. Manually inspect those summaries for coherence, missing issues, missing outcomes, and sentiment changes.
6. Expand to approximately 300 dialogues for the first quantitative baseline.
7. Run the same satisfaction assessment on:
   - the full dialogue;
   - the generated summary.
8. Optionally add customer-turns-only as a sensitivity analysis so agent language does not dominate the sentiment score.
9. Save every prediction and score in a reproducible results file.

### Required comparison

```text
Full dialogue -> sentiment/satisfaction assessment -> compare with gold label
BART summary  -> sentiment/satisfaction assessment -> compare with gold label
```

Use the same assessment method for both inputs. Otherwise, the comparison will not isolate the effect of summarization.

### Decision after the baseline

- If the summary retains most of the satisfaction signal and critical information, proceed to engineering and deployment.
- If it loses important information, inspect failure cases before fine-tuning.
- Fine-tune only when there is a documented failure mode that fine-tuning is likely to address.

## 7. Phase 2: Evaluation harness

Create a fixed evaluation script that can be rerun with one command.

### Primary metrics

- **Satisfaction-signal retention:** compare full-dialogue and summary performance against the same gold labels.
- **Spearman correlation:** for continuous satisfaction scores and sentiment scores.
- **Macro-F1:** for satisfied/neutral/dissatisfied or another categorical satisfaction label.
- **Sentiment flip rate:** percentage of dialogues where the summary changes the predicted sentiment category.
- **Sentiment alignment:** retain the v1 cosine-similarity measure as a secondary diagnostic.

### Human critical-information evaluation

Manually evaluate a sampled subset, ideally 50 to 100 dialogues, using a small checklist:

- Is the main issue preserved?
- Is the customer's goal preserved?
- Is the outcome or resolution preserved?
- Is the satisfaction signal preserved?
- Is the evidence quote actually present in the source dialogue?
- Does the summary introduce unsupported information?

Report the number of evaluators and treat a self-evaluation as exploratory, not as independent validation.

### Optional summary-quality metrics

- ROUGE-L and BERTScore only when independent reference summaries exist.
- Do not generate references with the same model and then use them as ground truth.
- Do not use ROUGE as the main business metric.

### Operational metrics

- p50 and p95 warm inference latency.
- Cold-start time.
- Peak memory usage.
- Container image size.
- Estimated cost per 1,000 requests, based on measured resource usage and current pricing.

### Set targets before final testing

Record the baseline first, then write acceptance targets before examining the final test results. An example target is that summary macro-F1 remains within five percentage points of the full-dialogue baseline. Adjust the target to the dataset and use case, and report the result even if it misses the target.

## 8. Phase 3: Optional fine-tuning

Only start this phase if the baseline shows a specific, fixable weakness.

### Tasks

1. Write a short failure analysis with 10 to 20 examples.
2. State the hypothesis, such as "fine-tuning on support dialogues will reduce omission of the final resolution."
3. Use Colab for experimentation and training.
4. Use mixed precision, gradient accumulation, and gradient checkpointing where needed.
5. Compare the base and fine-tuned models on the same untouched test set.
6. Stop if fine-tuning improves one metric while causing an unacceptable loss elsewhere.
7. Publish the checkpoint only if it improves the documented baseline.
8. Add a model card with training data, license, hardware, hyperparameters, evaluation results, intended use, and limitations.

Do not make fine-tuning a prerequisite for the API or cloud demo.

## 9. Phase 4: Refactor into a small application

Reuse the engineering style of [RAG Explorer](https://github.com/lorenzomontin/RAG_explorer): shared source code, tests, a reproducible evaluation script, Docker, and documented results.

### Suggested repository layout

```text
BARTsum/
├── src/bartsum/
│   ├── data.py
│   ├── summarize.py
│   ├── sentiment.py
│   ├── assessment.py
│   ├── evaluation.py
│   └── api.py
├── eval/
├── tests/
├── ui.py
├── Dockerfile
├── pyproject.toml
├── Makefile
├── BARTv2.md
└── README.md
```

### Engineering tasks

- Move reusable notebook logic into `src/bartsum/`.
- Use `uv`, `typer`, `pytest`, and `ruff` where practical.
- Keep notebooks only for exploration and plots.
- Add tests for data normalization, summary post-processing, assessment labels, API validation, and empty or malformed input.
- Make the evaluation script and application call the same underlying functions.
- Pin dependencies and document exact reproduction commands.
- Remove stale `Quick-summary` paths and other v1 documentation artifacts.

### API tasks

Implement `POST /analyze` with:

- Input validation.
- A structured JSON response.
- A model-version field.
- A health-check endpoint.
- Clear error responses for empty, malformed, or excessively long dialogues.
- No hardcoded credentials or restricted data.

### Interface tasks

Build the smallest useful interface:

- Paste dialogue or select a sample.
- Generate brief.
- Display summary, sentiment, satisfaction risk, and evidence.
- Confirm or correct the assessment.
- Record whether the brief was useful and what was missing.
- Avoid storing personal data; use local or consented feedback storage only.

## 10. Phase 5: Business validation and one iteration

### Minimum business artifact

Write a one-page problem brief containing:

- Target user.
- Current workflow and pain point.
- Proposed workflow.
- Expected value.
- Risks and limitations.
- Metrics that would support or reject the value hypothesis.

### Feedback

Show the demo to at least one potential user if possible. Ask:

- Is the summary sufficient for a first-pass review?
- Is the satisfaction-risk label useful or misleading?
- What important information is missing?
- Would you trust the evidence quote?
- What would prevent you from using this?

If no support professional is available, use a peer review and label it clearly as limited feedback.

### Optional review-time pilot

If feasible, compare reading full dialogues versus reading summaries on a small randomized set. Report the sample size and reviewer count. Do not claim general productivity gains from a small self-test.

### Iterate once

Choose the most important feedback item, make one focused change, and rerun the same evaluation. Document the before-and-after result.

## 11. Phase 6: Docker and GCP cloud test

### Local preparation

- Build a CPU-only Docker image.
- Include model weights at build time where practical, rather than downloading them on every cold start.
- Test the container locally before deploying.
- Measure image size and memory consumption.

### GCP deployment

- Push the image to Artifact Registry.
- Deploy to Cloud Run with minimum instances `0` and maximum instances `1` for the demo.
- Configure enough memory based on measurement, not on the 512 MiB assumption.
- Enable Cloud Logging.
- Store configuration and secrets outside the source code.
- Configure a billing budget and alerts.
- Remember that a standard budget alert does not automatically cap spending.

Useful references: [Cloud Run pricing](https://cloud.google.com/run/pricing) and [Cloud Billing budgets](https://docs.cloud.google.com/billing/docs/how-to/budgets).

### Cloud acceptance test

Call the deployed endpoint with 5 to 10 curated dialogues and record:

- Whether each request succeeds.
- Cold-start time.
- Warm p50 and p95 latency.
- Memory limits and observed usage.
- Example output quality.
- Estimated cost per 1,000 requests.

If BART-large is too slow or memory-heavy, test a smaller serving checkpoint or use a VM for batch scoring. Document the quality, latency, and cost trade-off instead of hiding it.

## 12. Suggested part-time schedule

### Days 1 to 2: Scope and data

- Request DCH-2 access.
- Write the one-page problem brief.
- Tag the v1 repository state.
- Build the Gepe55o loader and normalized schema.
- Inspect 20 generated summaries.

### Days 3 to 5: Baseline and evaluation

- Generate approximately 300 baseline summaries.
- Run full-dialogue versus summary evaluation.
- Add plots and save predictions.
- Perform the first human failure analysis.
- Decide whether fine-tuning is justified.

### Week 2: Application

- Refactor into `src/`.
- Add tests and reproducible commands.
- Implement FastAPI and the minimal interface.
- Run the evaluation again through the application code path.
- Collect initial user feedback.

### Week 3: Cloud and communication

- Build and test Docker.
- Deploy to Cloud Run.
- Record operational metrics and estimated cost.
- Make one feedback-driven iteration.
- Finish the README, results tables, limitations, and optional CV bullet.

Optional fine-tuning can add several days. Dataset approval time is not included.

## 13. Definition of done

### Research

- [ ] Dataset source, version, license, and preprocessing are documented.
- [ ] A fixed held-out test set exists.
- [ ] Full-dialogue and summary baselines use the same assessment method.
- [ ] Predictions and metrics are saved reproducibly.
- [ ] Human critical-information evaluation is reported.
- [ ] Failure cases and limitations are documented.

### Engineering

- [ ] Reusable logic lives in `src/`.
- [ ] Tests and linting pass.
- [ ] One command reproduces the evaluation.
- [ ] The API validates input and returns structured output.
- [ ] The app and evaluator share the same code path.

### Business

- [ ] Target user and workflow are explicit.
- [ ] The output is framed as decision support, not observed CSAT.
- [ ] At least one feedback round is documented.
- [ ] One feedback-driven iteration is completed.
- [ ] No unsupported productivity or production-readiness claims are made.

### Cloud

- [ ] Docker image builds and runs locally.
- [ ] Cloud endpoint passes the curated acceptance test.
- [ ] Cold start, warm latency, memory, and estimated cost are recorded.
- [ ] Billing alerts and instance limits are configured.
- [ ] No restricted raw data, PII, or secrets are committed.

## 14. README structure for the final repository

1. Business problem and target user.
2. Demo screenshot or short recorded walkthrough.
3. Architecture and user workflow.
4. Dataset source, license, and splits.
5. Baseline versus BARTsum v2 results.
6. Human evaluation and failure cases.
7. Installation and reproduction commands.
8. API contract and example request/response.
9. Cloud deployment and operational measurements.
10. Limitations, ethical considerations, and next steps.

## 15. Optional CV bullet template

> Developed and deployed a customer-support summarization API using BART, FastAPI, Docker, and GCP Cloud Run; compared full-dialogue and summary-based satisfaction assessments on N held-out conversations, with X macro-F1, Y sentiment-flip rate, and Z p95 latency.

Replace every placeholder with a measured result. Do not add GCP or FastAPI to the CV skills section until the implementation actually exists.

## 16. Reference links

- [Current BARTsum repository](https://github.com/lorenzomontin/BARTsum)
- [RAG Explorer engineering reference](https://github.com/lorenzomontin/RAG_explorer)
- [DCH-2 dataset overview](https://dialeval-2.github.io/DCH-2/)
- [DCH-2 access terms](https://dialeval-2.github.io/DCH-2/terms.html)
- [Gepe55o synthetic support dialogues](https://huggingface.co/datasets/Gepe55o/customer-support-dialogues)
- [Customer-support-csat alternative](https://hf.co/datasets/sharmila122125/customer-support-csat)
- [BART-large-CNN model card](https://hf.co/facebook/bart-large-cnn)
- [Cloud Run pricing](https://cloud.google.com/run/pricing)
- [Cloud Billing budget documentation](https://docs.cloud.google.com/billing/docs/how-to/budgets)