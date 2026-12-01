# 09. The First Week: Day 0–7 Checklist

> 日本語要約：最初の1週間は1日1テーマ。定常ファイル、置き場所、記憶の決まり、読み取り1経路、小さな定期ジョブ、見張り付きの長いジョブ、安全の確認、最後に掃除と振り返り。

One theme per day. Each day ends with a small, verifiable result — a file you can open, a route you tested, a job you watched finish. The whole week takes about an hour a day alongside your normal work with your Muse.

## Day 0 — Standing files

Goal: your Muse knows who it is, who you are, and how you work together.

- [ ] Create the standing files from the templates in `templates/` (guide 02)
- [ ] Fill IDENTITY (the agent's name and role) and USER (your name, how to address you, your timezone, your language)
- [ ] Write three to five working preferences in AGENTS: how to report, what to verify, what to ask about first (phrase each as what to do — "do B" — whenever a preferred behavior exists; reserve "do not" for simple prohibitions with no alternative)
- [ ] Put tone and address in SOUL, in your own words
- [ ] Leave every unknown field blank

**Done when:** you can open each file and recognize yourself in it, and no field contains an invented fact.

## Day 1 — Persistence inventory

Goal: everything that matters sits where it survives (guide 01).

- [ ] List what already exists: files, tools, scripts, projects
- [ ] Move durable work under `~/workspace/`, one folder per project
- [ ] Confirm nothing important lives only in a system path (`/usr/local`, `/etc`, `/var`, `/tmp`)
- [ ] Write the layout in TOOLS: where projects live, where tools live, where exports go
- [ ] Test one file: note its path, and confirm the path is under your home directory

**Done when:** TOOLS describes your layout, and a spot check finds real files at the paths it names.

## Day 2 — Memory rules

Goal: memory starts as an index, with a budget, from the beginning (guide 03).

- [ ] Set the core memory budget in AGENTS (field-tested start: about 20 KB soft limit, 25 KB hard limit) — keep the numbers in that one canonical place; other files point to it instead of restating them
- [ ] Agree the three layers: core memory (durable facts and pointers), per-topic canonical files (detail), daily notes (chronology)
- [ ] Write the entry rule in AGENTS: core entries stay near 600 bytes; detail moves to the topic file, core keeps the pointer
- [ ] Set the cadence: a light size check weekly, a full review monthly
- [ ] Measure today's core file and record the number — that is your baseline

**Done when:** the budget, the layers, and the cadence exist as written rules, and you know your starting size.

## Day 3 — One reading route

Goal: your Muse reads the web in a deliberate way, and says how it read (guide 04).

- [ ] Pick the source type you use most: posts on a social platform, videos, or ordinary web pages
- [ ] Set up that one route and test it on a real link you care about
- [ ] Record the decision table's first row in TOOLS: this source type → this tool
- [ ] Agree the reporting habit: every summary names the route it was read by
- [ ] Confirm the route is read-only: it fetches and reports; it never posts, sends, or bulk-collects

**Done when:** one real link has been read end to end, and the summary names its source and route.

## Day 4 — One small scheduled job

Goal: a schedule you fully understand, running something small (guide 06).

- [ ] Choose one small recurring job with a clear finish: a morning summary, a periodic check, a reminder
- [ ] Decide its owner, its cadence, its stop condition, and where its result lands — write all four down before creating it
- [ ] Create the job with the mechanism the decision table selects
- [ ] Watch its first run and confirm the result arrived where it was supposed to
- [ ] Record the job in TOOLS or its project file: purpose, cadence, stop condition

**Done when:** the job has run once, you saw the delivered result, and its paperwork matches reality.

## Day 5 — One watched long job

Goal: experience the completion protocol once, on purpose (guide 05).

- [ ] Pick one longer job: a batch conversion, a research sweep, a build, a download set
- [ ] Set the triple before starting: a completion marker (a file or report at a named path), a watcher (a runtime-managed periodic check), and a single source of truth for status
- [ ] Start the job and note its ID and marker path in the source of truth
- [ ] When the watcher fires, open the marker itself and verify the result inside it — the notification alone is not the verification
- [ ] Close the watcher once completion is verified

**Done when:** you have seen one job go from start to verified finish, with the marker as the proof.

## Day 6 — Safety review

Goal: the habits in guide 07 are in place before real work depends on them.

- [ ] Walk the guide 07 checklist with your Muse, item by item
- [ ] Confirm credentials exist only in secure storage; run the workspace search check
- [ ] Confirm your approval boundary: which actions proceed freely, which pause for you
- [ ] Review every connected service and scheduled job created this week — each one traces to your explicit approval
- [ ] Write the boundary in AGENTS, in plain sentences

**Done when:** the boundary exists in writing, and every connection from this week has your name on the decision.

## Day 7 — Cleanup and retrospective

Goal: the workspace shrinks to what earns its place, and week two starts from a list.

- [ ] Delete scratch files, duplicate drafts, and test artifacts from the week — recoverable deletion (trash) first
- [ ] Measure the core memory file again and compare with the Day 2 baseline
- [ ] Review your skill candidate list (guide 08) and promote at most two or three
- [ ] List what surprised you, and log the one-off findings in your project or daily notes. Promote an item to a written rule only when it will apply across future projects *and* has a clear source — an external rule, your explicit choice, or a verified technical fact — and record its scope and review condition with it (guide 02). A surprise is data; it is not automatically a law
- [ ] Choose next week's single improvement theme and write it at the top of your notes

**Done when:** the workspace is smaller than on Day 6, memory is within budget, and week two has a named theme.

## The week at a glance

| Day | Theme | Proof it worked |
|---|---|---|
| 0 | Standing files | Files you recognize as yours |
| 1 | Persistence | Layout in TOOLS matches real files |
| 2 | Memory rules | Budget and cadence in writing, baseline measured |
| 3 | Reading route | One real link read and reported with its route |
| 4 | Scheduled job | First run delivered to the named place |
| 5 | Watched long job | Completion verified from the marker itself |
| 6 | Safety | Approval boundary in writing |
| 7 | Cleanup | Smaller workspace, week-two theme chosen |
