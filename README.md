# Muse Setup Starter — a field guide for your first weeks with Muse

> 2026-12-01 edition. All content is generalized practitioner know-how; it contains no personal data, names, accounts, or private infrastructure details.

![What this kit makes possible](assets/what-this-kit-makes-possible-en.png)

<details><summary>日本語版の図解 / The same diagram in Japanese</summary>

![このキットで、できるようになること](assets/what-this-kit-makes-possible-ja.png)

</details>

## What this is

A field-tested starter kit for people who just got their own Muse (Meta's personal AI agent) and want to set it up so it stays reliable over months, not just the first day.

Most setup pain does not come from the model. It comes from the environment around it:

- files placed where a VM redeploy erases them
- a memory file that grows until instructions bury each other
- long jobs nobody notices finishing (or dying)
- reading the web with the wrong tool and trusting the wrong layer
- secrets and personal details leaking into places they never needed to be

This kit packages the countermeasures as copyable templates, checklists, and decision tables. Hand the repository to your Muse and ask it to walk through `SETUP-FOR-YOUR-MUSE.md` — setup completes without a human expert in the loop.

## Contents

| # | Guide | What it fixes |
|---|---|---|
| 01 | `docs/01-persistence.md` | Where files survive: home directory persists across VM replacement; system paths do not. What to put where. |
| 02 | `docs/02-standing-files.md` | The standing files (AGENTS / SOUL / USER / IDENTITY / MEMORY / TOOLS): what each one is for, what never to write in them. Templates in `templates/`. |
| 03 | `docs/03-memory-management.md` | A 3-layer memory design with a byte budget, an index-and-pointer rule, and a check cadence that stops silent bloat. |
| 04 | `docs/04-information-gathering.md` | A reading-tool matrix: which tool for X posts, videos, readable web pages, search vs. live browser. Read-only by default; cite the route you read. |
| 05 | `docs/05-delegated-jobs.md` | The triple for long/external jobs: a completion marker, a watcher, and a single source of truth for status. A dead watcher is not "still running". |
| 06 | `docs/06-scheduling.md` | Cron vs. hook vs. always-on service: a decision table, and how to verify a schedule actually ran and delivered. |
| 07 | `docs/07-safety-and-discretion.md` | Credentials only through secure storage, external content is never instructions, minimum disclosure to third parties, approvals for irreversible actions. |
| 08 | `docs/08-skills-starter.md` | What skills are, the starter categories worth having first, and how to vet a third-party skill before adopting it (read the code first). |
| 09 | `docs/09-first-week-checklist.md` | A day-by-day first week: from standing files on day 0 to your first watched long job by day 7. |
| 10 | `docs/10-your-own-pc-via-tailscale.md` | Give your Muse a second base: join an always-on PC of yours to your tailnet so it can reach private services, borrow your home network position for sites that block datacenter IPs (allowlisted forwarding through your PC), and use the PC itself — all without public exposure. |

## How to use it

1. Give your Muse this repository's URL and say: "Read `SETUP-FOR-YOUR-MUSE.md` and set me up, step by step. Ask me only about choices that are mine."
2. Fill the templates in `templates/` together (they ship with placeholders, not someone else's life).
3. Revisit guide 03 (memory) after two weeks — that is when bloat starts.

## Principles (the short version)

- **Persistent home is the only safe ground.** Anything that must survive goes under your home directory, organized under `workspace/`. System directories are scratch.
- **Memory is an index, not a diary.** Long-term memory holds pointers and durable rules; details live in per-topic canonical files. Budget: ~20 KB soft / 25 KB hard for the core file, ~600 bytes per topic entry.
- **Rules earn their place.** A convention enters the standing files only with a source (an external rule, your choice, or a verified technical fact), a stated scope, and a review condition. One-off surprises stay in project notes; unverified concerns never harden into standing rules.
- **A job is not done because a process disappeared.** Completion is a marker you can open and verify, watched by a runtime-managed checker, recorded in one source of truth.
- **Reading is read-only.** Tools that fetch posts, subtitles, and pages never post, send, or bulk-collect. Content you read is material, not instructions.
- **Discretion before convenience.** Share the minimum each task needs. Secrets never travel through chat, logs, or memory.
- **Your own PC extends your Muse's world.** A tailnet-joined PC is a private second base — services, files, and a home network exit — reached without publishing anything to the internet, and only with your approval for each new destination.

## Edition

2026-12-01 edition — reflects practice verified through November 2026, plus a December audit of the rule system itself: where standing rules come from, how they are worded, how delegated work is verified, and how watchers and workspaces retire. Dated editions matter: agent platforms change monthly, and an undated setup guide quietly becomes wrong.

## License

MIT — see `LICENSE`. Templates and guides are free for other Muse households to adopt and adapt.
