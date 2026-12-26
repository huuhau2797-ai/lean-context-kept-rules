# The method: lean loader, kept rules

How to organize an AI assistant's rule files so the part loaded into every session stays light while important rules still get followed. Distilled from a system in daily use, with all owner-specific rules removed; anyone can apply it to their own assistant.

## The problem

Rule files grow: every lesson, preference and procedure gets written down. Loading all of it into every session costs tokens, and load-bearing rules get buried among rarely used ones, so compliance drops. Cutting blindly makes the loader light but drops the rules that matter. Layering the load keeps it light without losing force.

## Seven principles

### 1. Three layers by frequency of need

- **Always loaded**: only what is needed in every session, or cannot be looked up in time. A few lines per item plus a pointer to detail.
- **Read when the task touches it**: procedures, principle sheets, topic files. Opened only for that kind of task.
- **Archive**: history, logs, milestone copies. Never loaded; consulted only for comparison.

The sorting criterion is frequency of need and cost of absence, not abstract importance. Something important but rare belongs in the read-when-touched layer, with a recognition signal so the assistant knows when to open it.

### 2. One fact, one home

Each rule and each number has exactly one home; everywhere else only a short pointer. Duplication is where contradictions come from: fix one copy and the other silently becomes wrong. When the home changes, sweep every place that repeats it in the same pass.

### 3. The loader keeps decision sentences; detail lives outside

In the always-loaded layer, each rule is the shortest decision sentence that still produces correct action: when it applies, what to do, what is forbidden. Explanation, examples and history live in the detail layer. Load-bearing rules — where one mistake has large consequences, such as deleting data, sending outward, spending money — stay verbatim and complete in the loader, never trimmed to a length target.

### 4. Pointers carry trigger signals

A pointer to a detail file is useless if the assistant does not know when to open it. Each loader pointer carries a short recognition signal: task type, keyword, situation. Generic form: "When the task touches X, read file Y first." The signal must be checkable from the request itself, not from a feeling.

### 5. Separate persona, operations, state, tools

Four kinds of content change at different rates and should not share one file:

- Persona and tone: changes rarely, short.
- Operating rules: changes when a lesson lands; the bulk of the loader.
- Current state and personalization: changes often; needs scheduled review to drop expired items.
- Tool notes: only the frequently used part in the loader; per-tool detail outside.

Mixing them means every state edit touches the rules, and nobody can tell which part is heavy.

### 6. Measure loader weight, keep a budget

Measure the loader in words or tokens; record it after each editing round. Set a ceiling: adding an item past the ceiling means demoting another item to a lower layer or merging duplicates. Without a budget the loader regrows within months. Measure twice, apart in time, before trusting a number.

### 7. Scheduled review, drop expired items

A fixed review rhythm for loader and state: merge duplicates, drop expired items, move history to the archive, check pointers still point at the right place. Report proposals first; the owner approves changes to rules, mechanical cleanup happens immediately.

## Applying it to a new system

1. List every rule file; measure each one's weight.
2. For each item ask: needed every session? What breaks if absent? Can it be looked up in time? Sort into the three layers by the answers.
3. Rewrite the loader as decision sentences with trigger-carrying pointers. Load-bearing rules verbatim.
4. Set a loader budget and a review schedule.
5. Measure again after a week of real use: which rules got violated, which trigger signals failed to catch their task. Fix signals before fixing content.

## Limits of the method

- Needs an assistant that can read files on demand and follow pointers; a weak model may skip trigger signals.
- Layering cuts loader tokens but adds detail-file reads; if every task touches detail, the gain is small.
- The method keeps rules from being buried; it does not make a wrong rule right. Rule quality still needs its own checks.
