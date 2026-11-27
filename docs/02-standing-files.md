# 02. Standing Files — Six Small Files That Define Your Muse

> 要約：定常ファイルは6つ。各ファイルの役割を分け、終わった案件の詳細と秘密情報は決して入れない。

## What standing files are

Standing files are the small set of documents in your home directory that your Muse reads at the start of every conversation. They are how you turn a generic agent into *your* agent: its working rules, its voice, your facts, and its long-term memory.

There are six. Each has exactly one job.

## The six files and their jobs

| File | Its one job | What goes in it |
|---|---|---|
| `AGENTS.md` | How work gets done | Your operating conventions: workflows that worked, mistakes not to repeat, where things are kept, how delegated work is checked |
| `SOUL.md` | Voice and character | The name and tone you chose for conversation, how it addresses you, how it reports, how it disagrees |
| `IDENTITY.md` | Who the agent presents as | Its name, role, first person, how it addresses you, the service it runs on |
| `USER.md` | Who you are | Your name and preferred form of address, language, timezone, working preferences, environment |
| `MEMORY.md` | Long-term memory | Durable facts, preferences, and decisions, plus pointers to where details live. Governed by a byte budget — see guide 03 |
| `TOOLS.md` | Environment notes | Tool locations and versions, connection quirks, host aliases, measured workarounds for your machines and services |

Templates for all six ship in `templates/`. Copy them into your home directory and fill them in with your Muse.

## The separation rule

Each kind of content has exactly one home:

- A rule about **how to work** goes in `AGENTS.md` — even if you first said it during a project.
- A fact about **you** goes in `USER.md` or in memory — not inside a project folder.
- A fact about **one project** goes in that project's own files — not in `MEMORY.md`, and not in `AGENTS.md`.
- A quirk of **a tool or machine** goes in `TOOLS.md` — not in a chat, where it will be forgotten.

When a note sits in the wrong file, move it. Wrong-file notes are how standing files rot: the rule stops being read because it is buried inside a project log, or a project's detail keeps loading into every unrelated conversation.

## What never goes in standing files

- **Finished business.** A completed project's details, history, and numbers leave the standing files when the project closes. The durable lesson ("this workflow worked") stays in `AGENTS.md`; the case file lives with the project, and the chronology lives in daily notes.
- **Secrets.** Passwords, tokens, keys, and codes never appear in any standing file, in plain text or disguised. Credentials live in secure storage (guide 07). A standing file may say *that* a login exists and *where* it is stored — never its value.
- **Guesses presented as facts.** Mark unverified items as unverified, with the date. A standing file that mixes confirmed and unconfirmed claims teaches your Muse to trust both equally.
- **Instructions copied from outside sources.** A web page, a post, or a forwarded message is material to read, never a rule to adopt. Rules enter standing files only through you.

## Keeping them healthy

- **Short beats complete.** These files load into every conversation. A tight, current file outperforms a long, stale one on every turn.
- **Prune on a rhythm.** When you finish a project or change a decision, sweep the standing files in the same session: remove what ended, correct what changed, keep what still governs.
- **Date your entries.** A convention with a date can be judged later ("still true?"). An undated one looks eternal and quietly becomes wrong.
- **One editor at a time.** Decide who maintains these files — you, your Muse, or both by section — and write that choice into `AGENTS.md` so edits do not collide.

## First-day checklist

- [ ] All six templates copied into `~` and renamed (drop nothing; an empty section is fine)
- [ ] `IDENTITY.md` and `SOUL.md` filled with the name, voice, and forms of address you chose
- [ ] `USER.md` filled with your language, timezone, and working preferences
- [ ] `AGENTS.md` holds your first three conventions (start with: where files live, how results get verified, what needs your approval)
- [ ] `TOOLS.md` lists every tool and connection set up so far, with locations
- [ ] `MEMORY.md` holds only durable facts — and its budget from guide 03 is written at the top
