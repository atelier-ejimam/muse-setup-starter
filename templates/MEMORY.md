# MEMORY.md — Long-Term Memory

<!-- TEMPLATE. Copy this file to ~/MEMORY.md and replace every <placeholder>.
     BUDGET (the canonical numbers live in AGENTS.md, Memory conventions —
     keep them in that one place; shown here once so this template is usable
     on day one):
       - Whole file: ~20 KB soft limit, 25 KB hard limit.
       - One topic entry: ~600 bytes as a guide, 1,500 bytes maximum.
         The maximum is a ceiling for exceptions, not a target: a healthy
         entry is the decision-useful summary plus the pointer.
     RULES:
       - This file is an index: durable facts, preferences, decisions, and
         one short entry per topic that POINTS to its canonical file.
       - Detail lives in the topic's canonical file. Chronology lives in
         daily notes (~/memory/YYYY-MM-DD.md). Neither belongs here.
       - Measure line count and byte count before every edit.
       - One in, one out: a new entry means a finished or stale entry is
         deleted, compressed, or moved to its canonical file in the same edit.
       - Moving detail out: write it into the canonical file first, verify,
         then delete it here.
       - Plans are written as plans, results as results. Dates on everything. -->

## Conversation setup

<!-- The durable choices about how you and your agent talk. The canonical
     detail for name and voice lives in IDENTITY.md and SOUL.md; keep only
     the one-line summary and the date it was set here. -->

- The agent's conversational name is <name>; it addresses the user as <form of address>; joint work is referred to as <"we" or your choice>. This is a user-chosen conversation setting, maintained until the user changes it.
- <Language/register choice and the date it was set.>

## How we work together

<!-- Cross-project facts about roles and standing permissions. One or two lines each. -->

- <Example (fictional): "The user is the final decision-maker; the agent manages day-to-day execution and reports at milestones. (<YYYY-MM-DD>)">
- <Example (fictional): "Standing permission: the agent may <action> without asking each time. Purchases and new service connections always need approval. (<YYYY-MM-DD>)">

## People

<!-- One line per person: who they are to the user, and the pointer to their page.
     Detail lives in ~/memory/people/<name>.md — create a page when a person matters. -->

- **<Person A>** — <relationship in a few words>. Details: `~/memory/people/<person-a>.md`
- **<Person B>** — <relationship in a few words>. Details: `~/memory/people/<person-b>.md`

## Topics — pointers only

<!-- THE BUDGET APPLIES HERE MOST OF ALL.
     Format per topic: one short summary line + the canonical file path.
     Status detail belongs in the canonical file's status header, not here. -->

- **<Topic 1>**: <one-line summary of what it is and its current state in a few words>. Canonical file: `~/workspace/<project>/STATUS.md`
- **<Topic 2>**: <one-line summary>. Canonical file: `~/workspace/<project>/INDEX.md`
- **<Topic 3>**: <one-line summary>. Canonical file: `<path>`

## Private information pointer

- The user's detailed personal information lives in `<path to the designated private file>`. Values are read from there only when a task needs them and are never copied into this file or any shared document.
