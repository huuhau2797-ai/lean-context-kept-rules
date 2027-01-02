# lean-context-kept-rules

# Your AI is drowning in its own rules. Cut 89%. Lose nothing.

**The secret isn't a bigger context window. It's knowing what never
needs to be loaded.**

Every AI assistant ends up the same way: a rule file that grows with
every lesson, every preference, every hard-won procedure — until the
rules that protect you are buried under thousands of words that rarely
matter. You pay for those tokens in every single session. Worse, your
agent stops seeing the rules that count.

This is the battle-tested three-layer system that ends it:

| | Loader | Rule compliance | Tasks correct |
|---|---:|---:|---:|
| Rule file loaded whole | 6,656 words | 97.9% | 24/24 |
| **This system** | **733 words** | **97.9%** | **24/24** |

**89% lighter. Identical compliance. Every load-bearing rule kept
verbatim** — deleting data, sending outward, spending money: the
guardrails that protect you never get trimmed, summarized, or
negotiated down to a length target.

Measured head-to-head across 72 runs, scoring fixed before the first
run, raw data published. Not a prompt hack. A system.

Tiếng Việt: [README.vi.md](README.vi.md)

## The cheat code

Seven principles, detailed in [docs/method.md](docs/method.md):

1. Split rules into three layers by how often they are needed: always
   loaded, read when the task touches them, archive.
2. One fact, one home; everywhere else only a short pointer.
3. The always-loaded layer keeps short decision sentences; load-bearing
   rules stay verbatim, never trimmed to a length target.
4. Every pointer carries a trigger signal checkable from the request itself.
5. Separate persona, operating rules, current state, and tool notes.
6. Measure loader weight and keep a budget ceiling.
7. Review on a schedule; drop expired items.

## Proof, not promises

Design fixed before any run, full detail in
[docs/measurement.md](docs/measurement.md). Raw answers and scoring
code in [data/](data/). Check every number yourself.

## License

MIT. See [LICENSE](LICENSE).

*Distilled from published research and open-source projects, rewritten
and battle-tested in a working personal AI system.*
