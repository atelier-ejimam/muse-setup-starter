# 08. Skills: What to Install First

> 日本語要約：初日は何も入れない。3回繰り返した作業と、間違えると困る手順だけがスキル化の候補になる。

## The short answer

**Install nothing on day one.**

A skill is a written playbook your Muse follows for a recurring task: the steps, the tools, the checks, and the stopping points. Skills earn their place by removing repeated explanation and repeated mistakes. On day one you have neither yet — you have guesses about what will recur. A week of real use replaces those guesses with a list.

## When a task becomes a skill candidate

A task qualifies when either condition holds:

1. **You have done it about three times** and explained the same preferences each time.
2. **A mistake is costly** — the steps are easy to get wrong, the order matters, or a skipped check causes real damage (a wrong recipient, a missed verification, a broken file).

Everything else stays as ordinary conversation. Ordinary conversation is flexible; a skill is a commitment to one fixed way of working. Commit only where the fixed way wins.

Keep a running candidate list in your notes from day one:

| Candidate task | Times done | Mistake cost | Verdict |
|---|---|---|---|
| (example) Weekly status summary in a fixed format | 3 | Low | Skill it |
| (example) One-off letter to a new contact | 1 | Low | Keep conversational |

Review the list at the end of week one (guide 09, Day 7) and promote at most two or three.

## Starter categories, in the order they usually pay off

1. **Reading and research** — how to read posts, videos, and pages in your world, and how to report what a source actually said. This recurs daily and shapes every other task.
2. **Writing in your voice** — your formats, your tone rules, your pre-publication checks. Valuable the first time you publish anything recurring.
3. **Documents you repeat** — the report, summary, or spreadsheet you produce on a cycle, with its template and its verification steps.
4. **Calendar and mail routines** — triage rules, drafting conventions, scheduling preferences. Check the connector for the service first: a connected account with clear conventions often needs no skill at all.
5. **Errands and life admin** — shopping, reservations, and lookups in your area. Connectors carry most of these; a skill adds your personal preferences (stores, budgets, seating, timing) on top.

The pattern: skills hold *your* preferences and procedures. Connectors hold *access* to services. Access comes first; preferences follow once you know yours.

## Writing your first skill

A useful skill is short and concrete. It contains:

- **When to use it** — the trigger in one or two sentences
- **The steps** — in order, each step checkable
- **The checks** — how you know each stage worked (a value to read back, a file to open, a status to confirm)
- **The stopping points** — where the agent pauses for the human: approvals, missing inputs, ambiguous results

Write it from a real completed task, while the details are fresh. Name the tools it uses. Leave out background theory; the skill is a playbook, not an essay.

## Vetting a third-party skill

Other people publish skills. Treat each one as untrusted code and instructions until you have read it. Reading it yourself — or having your Muse read it and report — takes minutes and settles the question.

Check these four things in the skill's files before it runs:

- [ ] **What it sends** — does it transmit any of your content, files, or identifiers anywhere? To which service, over which connection?
- [ ] **Where it connects** — list every external host, API, and account it touches. Each one is a new connection and needs your approval (guide 07).
- [ ] **What credentials it touches** — does it read tokens, keys, cookies, or password stores? For what operation? A reading skill that wants your mail credentials fails this check.
- [ ] **What it does by default** — scheduled runs, automatic sends, purchases, deletions, public posts. Defaults are the behavior you actually get.

Adopt in stages: read the code, run the smallest read-only piece first, watch what it does, then widen its scope. A skill that resists reading — bundled binaries with no source, instructions that say "do not inspect" — stays out.

## Habits that keep skills healthy

- One skill per task family. Two overlapping skills produce conflicting instructions.
- The skill file is the canonical procedure. When you change how a task works, change the skill in the same session, so the next run uses the new way.
- A skill that no longer matches reality is worse than no skill. Retire skills for tasks you stopped doing.
- **Verify loading, not just placement.** A skill counts as installed when three checks pass: the files are in place, its metadata (frontmatter: name, description, scope) is valid, and the runtime's loader actually lists it as available. A correct-looking file or link can still fail to load — usually over a missing metadata field — and the failure is silent until the day the skill is needed.
- **Track upstream freshness by content, not by version number.** The same version label can hide changed text. Compare content (a hash or a diff), read which steps actually changed, and then decide whether to update. A difference is a prompt to review, not proof of staleness — and no difference in the version string is not proof of freshness.
- **Audit by missed chances.** In a periodic review, do not just list which skills exist. Look for skills that had occasions to be used but were never chosen. That list is where maintenance pays off: fix the trigger wording, merge the overlap, or retire the skill honestly.
