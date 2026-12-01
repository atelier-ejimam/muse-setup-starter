# 03. Memory Management — An Index With a Budget, Not a Diary

> 要約：長期記憶は「索引＋予算」で運用する。詳細は話題ごとの正本へ、コアは20KB目安・25KB上限に収める。

## Why memory bloats

Long-term memory loads into every conversation, so every byte you store is a byte you pay for on every turn — in cost, in attention, and in accuracy. Three failure modes appear in almost every long-running setup:

1. **Bloat.** The core memory file grows until important rules sit buried among stale details, and the agent starts missing instructions that are technically "in there".
2. **Contradiction.** A finished topic stays written as "in progress", and an old decision sits next to the decision that replaced it. Faced with both, the agent picks one at random.
3. **Silent overflow.** Past a certain size, the tail of the file stops being read at all — with no warning. The last entries look saved and are effectively invisible.

None of these need better intentions. They need a budget, a structure, and a check rhythm. Experience confirms the pattern: a core file cleaned down once, with no budget in place, can grow back past its pre-cleanup size within days.

## The 3-layer structure

| Layer | What lives there | Rule |
|---|---|---|
| **Layer 0 — Core** (`MEMORY.md`) | Durable facts, preferences, decisions, and one short entry per topic: the point, plus a pointer to its canonical file | Index only. If a paragraph explains *how a topic works*, it belongs in layer 1 |
| **Layer 1 — Canonical topic files** (one per project or theme, in that project's folder) | The detail: current status, history, decisions, next step. Each file opens with a status header (state, next step, owner, date) | One canonical file per topic. Status lives here, never copied into the core |
| **Layer 2 — Daily notes** (one file per day) | Chronology: what happened, what was tried, what was said | Append freely. Daily notes are searched on demand; they do not load into every conversation |

The core points; the canonical files explain; the daily notes remember the order things happened in.

## The byte budget

Write these numbers at the top of your `MEMORY.md` and treat them as the file's constitution:

- **Whole core file: ~20 KB soft limit, 25 KB hard limit.**
- **One topic entry: ~600 bytes as a guide, 1,500 bytes maximum.**
- A topic entry is a summary and a pointer. The moment an entry needs its third paragraph, the detail moves to the topic's canonical file and the entry shrinks back to a pointer.

At the soft limit, compress before you store anything new. At the hard limit, storing stops until compression happens — because past that size, you are writing into a file whose tail may not be read.

Two clarifications that keep the budget honest:

- **The numbers live in one place.** Keep the budget figures in a single canonical section (the memory conventions in `AGENTS.md`) and point to that section from `MEMORY.md` and other guides instead of restating them. Numbers copied into three files drift into three different budgets.
- **The per-entry maximum is a ceiling, not a target.** A healthy topic entry is a few lines: the summary a decision needs, plus the pointer. The moment an entry grows paragraphs of status or procedure, that content belongs in the canonical file (see "Status lives in one place") — the 1,500-byte limit exists for rare exceptions, not as room to fill.

## Working rules

### Measure before you edit
Before every edit to the core file, measure it: line count and byte count. Know which side of the budget you are on *before* you write, not after. When you are near the limit, compressing or moving content out comes first; the new entry comes second.

### Balance: one in, one out
Every time an entry goes in, something comes out: a finished topic is deleted, a stale entry is compressed, or a detailed entry moves to its canonical file. Memory stays flat by accounting, not by occasional heroics.

### Move atomically: canonical first, delete second
Moving detail out of the core is a two-step transaction, in this order:

1. Write the detail into the topic's canonical file, complete enough to stand alone.
2. Verify it is there.
3. Only then delete it from the core, leaving the short pointer entry.

Reversing the order loses information. Skipping step 1 and "just referencing" a file that never received the detail is how pointers end up pointing at nothing.

### Status lives in one place
A topic's current status is written in its canonical file's status header — and nowhere else. The core entry does not repeat it. Summaries and dashboards are generated from those headers, so a status written twice is a contradiction waiting for a reader.

### Entry discipline
- Record facts and decisions, each with its date.
- A plan is not a result. Write plans as plans and results as results; memory that confuses the two manufactures false history.
- Personal values (addresses, account numbers, amounts) live in a single designated private file, referenced by pointer. The core names the pointer, never the value.
- When a decision changes, the old entry is removed in the same edit that stores the new one. History belongs in the daily notes and the canonical file.

## The check rhythm

Two cadences, both cheap:

- **Weekly light check (a few minutes).** Measure the core file. List the entries that crossed 1,500 bytes and anything that ended this week. Report only when something needs action; silence is a valid result. If your agent works across many parallel conversations (a side chat per topic, for example), run this check daily instead: a decision updated in one conversation and stale in the memory file is exactly the drift this check exists to catch.
- **Monthly full audit.** Measure per-section sizes, find the longest entries, spot duplicated rules and contradicted decisions, and verify that every pointer in the core still resolves to a real canonical file. Compress and prune with the human's approval; the audit proposes, it does not silently rewrite.

Set both checks up as scheduled jobs (guide 06) with a named owner and a stop condition, so the rhythm survives busy weeks.

## Signs you are overdue

- Your agent "forgot" a rule you are sure you gave it → check the core's size and where that rule sits in the file.
- Your agent seems to have "stopped following the rules" in general → inspect the infrastructure before blaming the model: an over-budget core file, a skill that never actually loaded, a stale copy of a file on another machine, or two rules that contradict each other. Apparent model regression is very often a filing problem.
- Two entries disagree → a decision changed and the old one was never removed.
- The core grew every week this month → the one-in-one-out balance is not running.
- A topic entry reads like a report → it is layer-1 content wearing a layer-0 costume. Move it.

## Checklist

- [ ] Budget (20 KB soft / 25 KB hard, ~600 bytes per entry, 1,500 max) written at the top of `MEMORY.md`
- [ ] Every active topic has a canonical file with a status header; every core entry points to one
- [ ] Daily notes exist and the chronology goes there, not into the core
- [ ] Measure-before-edit and one-in-one-out are written into `AGENTS.md` as conventions
- [ ] Weekly light check and monthly audit are scheduled, with an owner each
