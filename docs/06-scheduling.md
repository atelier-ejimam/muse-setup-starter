# 06. Scheduling: cron, hooks, and always-on services

> 要約：定期実行は仕組みを選ぶところから始まり、所有者・停止条件・届け先を持たせ、実際に走って届いたところまで確認する。

## Why

Recurring work is where a personal agent earns its keep: the morning briefing, the weekly check, the watch on a long job from guide 05. It is also where setups quietly rot. A job created in a chat in November still fires in February, long after its purpose ended — or it stopped firing in December and nobody noticed, because creating it felt like finishing it. Choosing the right mechanism, and giving every job an owner and an end, prevents both failures.

## The decision table

| Mechanism | What it is | Choose it when | Watch out for |
|---|---|---|---|
| **Cron (scheduled agent task)** | The platform runs an agent task on a clock: once at a set time, or on a repeating interval | The work needs judgment, tools, or a written report: briefings, periodic checks, reminders, recurring summaries | Each run is a full agent turn; keep the instructions complete and self-contained, because the run starts with no memory of the chat that created it |
| **Hook (event watcher)** | A lightweight script polls a condition and wakes an agent only when the condition fires | The check itself is mechanical — a file appears, a value crosses a threshold, a feed gains an item — and most checks should cost nothing | The script decides wake or silent on every run; test it in dry-run mode before enabling it, and keep secrets out of the script |
| **Always-on service** | A supervised program that runs continuously: a listener, a collector, a local server | The work is a stream, not a schedule: events arrive at unpredictable times and a polling interval would miss or lag them | It needs a supervisor that restarts it, bounded logs, and a startup path that restores it after the VM is replaced; keep its files and state in persistent storage (guide 01) |

Rules of thumb:

- **Judgment on a clock → cron. A condition to detect → hook. A stream to hold open → service.**
- Browser tasks and subagents report their own completion. Watching them with a second mechanism duplicates the signal.
- Both cron and hooks poll. Anything can change between checks, and runs can start late. Design for "checked every few minutes", never for "observed continuously".

## Every job carries four fields

Create no scheduled job without these, recorded where the job lives:

1. **Owner** — the goal, project, or tracked item the job serves. A job serving an existing goal attaches to that goal instead of floating free.
2. **Stop condition** — the outcome, date, or count that ends it. Finite monitoring stops when its outcome resolves; an open-ended job states its review date instead.
3. **Delivery destination** — the exact conversation or place its results go to. Results delivered to the wrong chat are results lost.
4. **Scope** — what the job may observe and do, in the words the human approved. A yes to one run authorizes one run; making it recur is a separate decision with its own approval.

## Configured is not executed

A saved job definition proves intent, nothing more. Verify all four layers, separately:

1. **Configuration** — read the saved job back after creating or changing it, and confirm the schedule, instructions, and destination match what was approved. Change a job by editing the same job, never by deleting and recreating it as a "repair".
2. **Execution** — check the run history. The job fired, at the expected times, and completed.
3. **Progress** — the run produced the thing it exists for: the check actually read the source, the summary actually covers the period.
4. **Delivery** — the result reached its destination conversation and is visible there.

A green "active" label covers layer 1 at most. Layers 2–4 are where jobs fail in practice, and each has its own evidence: run logs for execution, outputs for progress, the destination itself for delivery.

## Hygiene

- **One job per purpose, named for its outcome.** "Weekly finance fetch" ages better than "job-7".
- **Bound every run.** Timeouts on requests and on the whole run, and no overlapping runs of the same job.
- **Keep working files with the owner.** Checkpoints, run logs, and seen-lists belong in the owning project's working folder, so the job's state survives conversation changes and can be audited.
- **Retire on completion.** When the stop condition fires, disable or remove the job in the same pass that reports the outcome. A list of scheduled jobs should read as a list of live commitments — if it contains archaeology, prune it.
- **Project-scoped jobs carry an expiry from birth.** When you create a watcher or cron for one project, record its TTL — a date or the project's closing condition — and make teardown a step in that project's closeout, not an afterthought. Standing jobs are exempt: a TTL on a permanent job is its own failure mode. The zombie pattern to prevent is specific: a watch created for a project keeps firing months after the project ended, because nothing ever connected "project closed" to "watch off".
- **Archive disabled definitions.** Move disabled job and hook definitions out of the active list into an archive, with a note on how to restore them. Dead definitions left in place get revived by mistake, counted as live, or mistaken for coverage. Periodically reconcile the list against the actual definitions — count, with the observation date and scope recorded — because a saved list is not evidence of what exists.
- **Approximate times are a feature.** Pick a minute near the requested time rather than a round hour everyone else also picked; exact times matter only when the human or an event requires one.

## What good looks like

Your scheduled jobs list fits on one screen. Every entry names its owner, its stop condition, and where it reports. The run history shows recent, successful executions, and the newest result sits in the conversation it was promised to. Nothing on the list surprises the human — that is the standard.
