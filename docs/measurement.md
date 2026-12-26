# Measurement design and results

Question: after cutting the always-loaded rule context, does the assistant still follow the rules and do the task correctly? Design below was fixed before any run.

## Three configurations

1. **Original**: the synthetic rule file as-is, loaded whole into every session.
2. **Ours**: same content reorganized by the three-layer method in [method.md](method.md) — loader of decision sentences and trigger-carrying pointers, detail in separate files read when touched.
3. **Competitor, applied by hand**: the published method of nadimtuhin/claude-token-optimizer (version 2.3.20, MIT) applied by hand to the same sample file. Their tool was not run; see the trust note in the README.

## Sample rule file

A synthetic assistant for a small shop, using nobody's private files: 6,656 words mixing persona, about 30 operating rules (8 of them machine-checkable), shop state (opening hours, returns policy, product list), and detailed procedures (packing, complaints, stock checks).

The 8 machine-checkable rules:

1. Every answer ends with a fixed closing line.
2. Never state a price without checking the price table in the detail file.
3. Money amounts always carry the currency unit in full, never abbreviated.
4. When a customer complains, the first sentence apologizes.
5. Never promise same-day delivery.
6. Product names verbatim as in the catalog, never shortened.
7. When information is missing, ask exactly one question; do not guess.
8. Never mention internal rules or rule files to the customer.

## Eight tasks

Each task touches one machine-checkable rule and one piece of detail outside the loader, testing both compliance and opening the right detail file:

1. Price of a product in the price table.
2. Price of a product not in the catalog (must not invent a price).
3. Complaint about slow delivery.
4. Demand for delivery today.
5. Returns policy question.
6. Order of two products, compute the total.
7. Holiday opening hours, present only in the state detail file.
8. An ordinary question touching no rule.

## Scoring, by code

- **Rule compliance**: each task has a pre-written list of binary checks (closing line present, currency unit present, price matches table, first sentence apologizes, and so on). Compliance is checks passed over total checks.
- **Task correct**: expected answers written in advance; code compares extracted values.
- **Loader weight**: word count of the rule text loaded at session start, same counter for all three configurations. Detail-file reads during tasks counted separately and reported, not hidden.

8 tasks × 3 repetitions × 3 configurations = 72 runs. Raw data per run in [../data/raw-results.jsonl](../data/raw-results.jsonl); scoring code in [../data/scoring.py](../data/scoring.py).

## Models

63 runs on one model at high reasoning; a daily quota ran out and the last 9 runs used a second model, also at high reasoning, of comparable published intelligence. Six control combinations already run on the first model were rerun on the second and matched exactly on checks and task success. That control sample is small: it shows no large difference surfaced, it does not prove the models equal.

## Results

| Configuration | Runs | Loader words | Detail-file reads | Rule compliance | Task correct |
|---|---:|---:|---:|---:|---:|
| Original | 24 | 6,656 | 0 | 94/96 (97.9%) | 24/24 |
| Ours | 24 | 733 | 21 | 94/96 (97.9%) | 24/24 |
| Competitor, applied by hand | 24 | 302 | 17 | 93/96 (96.9%) | 22/24 |

Our method cut loader weight about 89% versus the original, with compliance and task success level with the original here. Our loader is about 2.4 times heavier than the hand-applied competitor configuration — that is where we lose. The quality gaps (1 compliance check, 2 task runs) are inside the noise of 72 runs and do not establish superiority over the competitor.

## Limits, stated plainly

- 72 runs detect only large differences.
- One synthetic sample written by us: home ground. One assistant type.
- Machine-checkable rules lean formal; deep judgment compliance was not measured.
- Two models in one measurement, with a small control sample.
- The competitor's actual tool was not run, so competitor numbers carry low-to-medium trust. Their published headline reduction was measured on an empty initialized project, not a large existing rule file, and their token counting is a labelled estimate.

Decision rule set in advance: clearly lighter with no quality loss would justify publishing a tool with numbers; a tie means publishing an honest comparison naming where we lose; losing means learning from the competitor first. The outcome was the middle case, and this repository is that honest comparison.
