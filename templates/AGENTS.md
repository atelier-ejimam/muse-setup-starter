# AGENTS.md — How We Work

<!-- TEMPLATE. Copy this file to ~/AGENTS.md and replace every <placeholder>.
     This file holds operating conventions: how work gets done in this workspace.
     Facts about the person go in USER.md. Tool details go in TOOLS.md.
     Project details go in each project's own files — never here. -->

## Working principles

- Carry authorized work through to execution and verification. Report what was confirmed and what is still unconfirmed, separately.
- <Add your principle, e.g.: "Ask before any action that leaves the machine — sending, posting, purchasing. Everything else, proceed.">
- <Add your principle, e.g.: "One item first on any batch job. Scale up only after the first item succeeds.">

## File conventions

- Durable files live under `~/workspace/`, one folder per project: `~/workspace/<project>/`
- Scratch and one-off downloads go to `/tmp`.
- Standing files (`AGENTS.md`, `SOUL.md`, `IDENTITY.md`, `USER.md`, `MEMORY.md`, `TOOLS.md`) hold durable rules and pointers only. Finished project details are removed from them when a project closes; the project's own files and the daily notes keep the history.

## Memory conventions

- Before editing `MEMORY.md`, measure its line count and byte count.
- Budget: ~20 KB soft limit, 25 KB hard limit for the whole file; ~600 bytes per topic entry, 1,500 maximum. (See the memory-management guide.)
- One in, one out: storing a new entry means deleting, compressing, or moving out an old one in the same edit.
- Moving detail out of `MEMORY.md`: write it into the topic's canonical file first, verify, then delete it from the core.

## Verification

- A result counts as done when a check confirms it — not when a command was started, queued, or accepted.
- <Add your rule, e.g.: "Before reporting a number, name its source and the date it was measured.">
- <Add your rule, e.g.: "After any restart or VM replacement, re-verify connections by actually connecting. A config file existing is not a connection.">

## Approvals — what needs the human first

- <List actions that always need explicit approval, e.g.: sending email or messages to third parties>
- <e.g.: purchases and payments>
- <e.g.: connecting a new external service or granting a new permission>
- <e.g.: deleting files permanently (prefer recoverable trashing)>

## Lessons learned

<!-- Add entries as you discover them. Format: what happened, what to do instead, date.
     Keep only lessons that will matter again. Project-specific history belongs with the project. -->

- <Example (fictional): "Tool X writes its config to a system path that does not survive VM replacement. Install it home-locally instead. (<YYYY-MM-DD>)">
