# lean-context-kept-rules

Cut the always-loaded rule context of an AI assistant by about 89% while keeping rule compliance on a small, pre-registered measurement — and lose to a hand-applied competitor method on loader weight. This repository publishes the method, the measurement design fixed before running, the full results including where we lose, and the raw data. It does **not** claim to beat the competitor.

Tiếng Việt: [README.vi.md](README.vi.md)

## The problem

An assistant's rule files grow over time: every lesson, preference and procedure gets written down. Loading all of it into every session costs tokens, and worse, load-bearing rules get buried among rarely used ones, so compliance drops. Cutting blindly makes the loader light but drops the rules that matter.

## The method in brief

Seven principles, detailed in [docs/method.md](docs/method.md):

1. Split rules into three layers by how often they are needed: always loaded, read when the task touches them, archive.
2. One fact, one home; everywhere else only a short pointer.
3. The always-loaded layer keeps short decision sentences; load-bearing rules (deleting data, sending outward, spending money) stay verbatim, never trimmed to a length target.
4. Every pointer carries a trigger signal checkable from the request itself.
5. Separate persona, operating rules, current state, and tool notes — they change at different rates.
6. Measure loader weight and keep a budget ceiling.
7. Review on a schedule; drop expired items, check pointers still point at the right place.

## The measurement

Design fixed before any run; see [docs/measurement.md](docs/measurement.md). One synthetic rule file for a small shop assistant (6,656 words, 8 machine-checkable rules), 8 tasks, 3 repetitions, 3 configurations = 72 runs. Scoring by code written in advance, not by impression.

| Configuration | Runs | Loader words | Detail-file reads | Rule compliance | Task correct |
|---|---:|---:|---:|---:|---:|
| Original file, loaded whole | 24 | 6,656 | 0 | 94/96 (97.9%) | 24/24 |
| Our three-layer method | 24 | 733 | 21 | 94/96 (97.9%) | 24/24 |
| Competitor method, applied by hand | 24 | 302 | 17 | 93/96 (96.9%) | 22/24 |

What this shows: our method cut loader weight by about 89% versus the original and kept compliance and task success level with the original on this measurement.

Where we lose: our loader is about 2.4 times heavier than the hand-applied competitor configuration, because load-bearing rules stay verbatim. The compliance gap (1 check) and task gap (2 runs) are inside the noise of 72 runs, so this measurement does **not** establish that we beat the competitor on quality.

## How much to trust the competitor numbers

Low to medium. The competitor configuration was applied by hand from the published method of [nadimtuhin/claude-token-optimizer](https://github.com/nadimtuhin/claude-token-optimizer) (version 2.3.20, MIT); we did not run their tool. Reading their source: token counting uses a Claude 2 tokenizer and is labelled an estimate by the authors; their headline reduction (about 11,000 to 800 tokens, 93%) was measured on an empty project after initialization plus the author's own rules, not on a large existing rule file like our sample, so it cannot be reproduced under our conditions or compared directly. Our hand-applied version also kept 8 load-bearing rules verbatim in the loader, which may be more generous than their automatic compression; their true loader weight and compliance on our sample are unknown.

## Limits

- 72 runs detect only large differences; a few percent is noise.
- One synthetic rule file written by us — home ground. One assistant type.
- Machine-checkable rules lean formal; deep judgment rules were not measured.
- Two models in one measurement: 63 runs on one model, the last 9 on a second model after a daily quota ran out. Six control combinations rerun on the second model matched the first model exactly on checks and task success; that sample is small and only shows no large difference surfaced.
- The competitor tool itself was not run.

A stronger claim would need running the competitor's actual tool on the same sample and measuring on rule files written by strangers.

## Data

- [data/raw-results.jsonl](data/raw-results.jsonl) — all 72 runs: configuration, task, repetition, answer, per-check results, model.
- [data/raw-control.jsonl](data/raw-control.jsonl) — 6 control runs on the second model.
- [data/scoring.py](data/scoring.py) — the scoring code fixed before running.

## Acknowledgment

These principles were distilled from published research and open-source projects, then rewritten and tested in our own system. The underlying ideas belong to their original authors; the wording, selection and arrangement here are ours.

## License

MIT. See [LICENSE](LICENSE).
