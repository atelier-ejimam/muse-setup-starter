# AGENTS.md — How We Work

<!-- TEMPLATE. Copy this file to ~/AGENTS.md and replace every <placeholder>.
     This file holds operating conventions: how work gets done in this workspace.
     Facts about the person go in USER.md. Tool details go in TOOLS.md.
     Project details go in each project's own files — never here. -->

## Working principles

- Carry authorized work through to execution and verification. Report what was confirmed and what is still unconfirmed, separately.
- Never fall back or downgrade silently. When a primary tool, route, or model fails and an alternative is used, attach four items to the result: (1) first choice, (2) failure reason, (3) fallback used, (4) evidence or quality lost. When resuming a session, restate the intended model or capability tier explicitly — a silent restart on a default is a downgrade nobody chose.
- When blocked by a permission or access error, do not stop at the error message. Report four items in one message: (1) the failed operation, (2) the minimum permission needed and where to grant it, (3) what was completed without it, (4) the exact resume point.
- Clean up after each task: close the windows, apps, terminals, and browser tabs you opened for the work, on this machine and any paired PC. Close only what you opened; leave anything of unclear origin untouched.
- <Add your principle, e.g.: "Ask before any action that leaves the machine — sending, posting, purchasing. Everything else, proceed.">
- <Add your principle, e.g.: "One item first on any batch job. Scale up only after the first item succeeds.">

## File conventions

- Durable files live under `~/workspace/`, one folder per project: `~/workspace/<project>/`
- Scratch and one-off downloads go to `/tmp`.
- Standing files (`AGENTS.md`, `SOUL.md`, `IDENTITY.md`, `USER.md`, `MEMORY.md`, `TOOLS.md`) hold durable rules and pointers only. Finished project details are removed from them when a project closes; the project's own files and the daily notes keep the history.

## Memory conventions

- Before editing `MEMORY.md`, measure its line count and byte count.
- Budget: ~20 KB soft limit, 25 KB hard limit for the whole file; ~600 bytes per topic entry, 1,500 maximum. These numbers live in this section as the single source — other files point here instead of restating them. (See the memory-management guide.)
- One in, one out: storing a new entry means deleting, compressing, or moving out an old one in the same edit.
- Moving detail out of `MEMORY.md`: write it into the topic's canonical file first, verify, then delete it from the core.

## Verification

- A result counts as done when a check confirms it — not when a command was started, queued, or accepted.
- Verify completion independently of the worker's report: the artifact exists, it was read back, and each acceptance criterion was checked (target, check performed, result, or the reason it stays unverified). Track *process exited*, *artifact present*, and *verification passed* as separate states — they fail independently.
- Stamp every count, inventory, and status claim with its observation date, source, and scope. A past success record is a snapshot of that day, never proof of the current state.
- <Add your rule, e.g.: "Before reporting a number, name its source and the date it was measured.">
- <Add your rule, e.g.: "After any restart or VM replacement, re-verify connections by actually connecting. A config file existing is not a connection.">

## Delegation and capability tiers

- Delegation is a means, not a goal. If the handoff cost — context the delegate must be given, results you must re-check — exceeds the savings, do the work directly.
- High-cognition work (design, judgment, evaluation criteria, complex creation) goes to the top capability tier. Lower-cost subagents handle exploration, routine steps, and bounded subtasks.
- Write standing delegation rules by capability tier, never by fixed model names; specific model choices live in the project's files. Review the tiers when model generations or the capability mix change.

## Approvals — what needs the human first

- <List actions that always need explicit approval, e.g.: sending email or messages to third parties>
- <e.g.: purchases and payments>
- <e.g.: connecting a new external service or granting a new permission>
- <e.g.: deleting files permanently (prefer recoverable trashing)>

## Lessons learned

<!-- Add an entry only when BOTH hold: it will apply to future projects, AND it has a
     clear source — an external rule, the owner's explicit choice, or a verified
     technical fact. Record the source, the scope it applies to, and its review
     condition with the entry. One-off observations and unverified concerns stay
     in the project files or daily notes as proposals; they do not become
     standing rules. Format: what happened, what to do instead, date.
     Project-specific history belongs with the project. (See guide 02, the
     promotion gate.) -->

- <Example (fictional): "Tool X writes its config to a system path that does not survive VM replacement. Install it home-locally instead. (<YYYY-MM-DD>)">
