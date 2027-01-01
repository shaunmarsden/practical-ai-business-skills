# What the runner adds beyond a simple review prompt

This is a **method comparison**, not a measured head-to-head experiment with a live language model.

A prompt such as "Compare these outputs with these expectations and tell me what failed" can provide useful explanations, but its answer may vary and it provides no reproducible mechanical check without additional tooling.

The included Python runner compares specified JSON values deterministically, checks IDs and missing fields, and outputs machine-readable findings and a Markdown report. It does **not** understand whether a free-text answer is good or accurate. Prompt-only review can inspect semantic content but may make unsupported judgements; neither approach substitutes for human review.

For a fair future head-to-head test:
1. Freeze a task-specific case set, severity definitions and expected fields before testing.
2. Save real model outputs independently without including answer keys in the model request.
3. Provide a reviewer model the same saved outputs and expectations, ask a short review prompt, and preserve its verbatim response.
4. Compare its findings to deterministic results using pre-agreed metrics: missed critical failures, false alerts, case-ID coverage, reproducibility and reviewer time.
5. Review disagreements manually and publish raw inputs/outputs only when authorised.

**Evidence boundary:** Only the synthetic controls supplied in this bundle have been exercised here. There is no real-model comparison or evidence of superiority over a prompt.
