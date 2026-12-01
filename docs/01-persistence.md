# 01. Persistence — Put Everything That Matters Under Your Home Directory

> 要約：残したいものはすべてホームディレクトリ（`~/workspace/`）に置く。システム側のパスは使い捨てとして扱う。

## The one rule

Your Muse runs on a virtual machine. The VM can be restarted, replaced, or redeployed, and when that happens the filesystem splits in two:

- **Your home directory (`~`) survives.** Everything under it comes back exactly as you left it.
- **System paths are scratch.** Files under `/usr/local/bin`, `/etc`, `/var`, `/opt`, or `/tmp` can vanish on replacement, even when the tool that used them still works.

So the rule is simple: **anything that must survive goes under your home directory, organized under `~/workspace/`.** Treat every system path as a cache you can rebuild, never as storage.

## What goes where

| Kind of thing | Put it here | Why |
|---|---|---|
| Standing files (AGENTS, SOUL, USER, IDENTITY, MEMORY, TOOLS) | `~/` | They define how your Muse works; they must survive everything |
| Projects, documents, deliverables | `~/workspace/<project>/` | One folder per project keeps work findable months later |
| Your own tools and scripts | `~/workspace/tools/` | A tool installed only into a system path disappears with the VM |
| Tool installs you rely on | Under `~` (for example `~/.local/` or a folder in `~/workspace/tools/`) | Home-local installs survive; system-wide installs do not |
| Working state, logs, checkpoints | `~/workspace/<project>/` (a `hidden_files/` subfolder works well) | A long job that loses its checkpoint restarts from zero |
| Secrets and credentials | The platform's secure storage only | Never in plain files, and never in memory files (see guide 07) |
| Throwaway downloads, page scrapes, test output | `/tmp` | Scratch is what `/tmp` is for; keep it out of your durable folders |

## Habits that make this work

- **Name folders for the topic, not the date.** `~/workspace/tax-2026/` beats `~/workspace/new-stuff-2/`. Future sessions search by topic.
- **Keep one canonical copy.** When a project has a home repository or a designated folder, that copy is the truth. Review copies and exports are disposable; the canonical copy is the one you maintain.
- **Version-control your standing files.** A private repository mirroring your standing files (with no secrets in it) gives you history and a way back after a bad edit. If you automate the mirroring, add two safeguards: scan the outgoing diff for credential values and personal data before each push — and make a blocked sync visible, never silent — and compare the managed file list between runs, so a file deleted locally is removed from the mirror deliberately, not left behind as a ghost and not dropped by accident.
- **Record where things live in TOOLS.md.** A tool you installed in an unusual place is a tool your future self cannot find. One line per tool: what it is, where it is, how you invoke it.

## After a restart or replacement: verify, do not assume

A surviving config file proves the file survived. It proves nothing about the connection, account, or service behind it. After any restart, replacement, or redeploy, re-verify the things you depend on:

- [ ] Standing files are present and readable
- [ ] Each external connection you rely on actually connects (run its status check; open one real item)
- [ ] Scheduled jobs and watchers are still registered and enabled as intended
- [ ] Tools in `~/workspace/tools/` still run (invoke one command from each)
- [ ] Anything you had installed system-wide is reinstalled home-locally, or crossed off the list

Write the result of that check into TOOLS.md with the date. "Verified working on <date>" is a fact; "the config file exists" is a guess.

## Quick self-test

Ask your Muse: "If this VM were replaced tonight, what would we lose?" Every item on the answer list is either scratch you accept losing, or a file to move under `~` today.
