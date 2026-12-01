# 05. Delegated jobs: markers, watchers, and one source of truth

> 要約：長いジョブには「完了マーカー＋見張り＋状態の正本」の3点セットを用意し、結果そのものを開いて確認してから報告する。

## Why

Sooner or later your Muse launches work it cannot watch directly: a training run on an external GPU service, a batch job on your own PC, a build on a CI system, a render that takes hours. These jobs outlive the conversation that started them. Without a protocol, their status lives in someone's memory of a log line — and the two classic failures follow: a finished job nobody collects, and a dead job everybody believes is still running.

## The triple

Every long or external job gets three things, set up at launch time, as a set:

### 1. A completion marker

The job itself writes a marker when it finishes: a report file, a DONE file, or a result artifact at a path named in the launch instructions. The marker's location is decided before the job starts, and the launch instructions to the worker state it explicitly.

- The marker is a thing you can open: it carries the outcome, the key numbers, and links or paths to the full results.
- Success and failure both write markers, with different names or a status field inside. Silence is never a status.

### 2. A watcher

A runtime-managed checker looks for the marker every few minutes and wakes the agent when it appears. Use the platform's own scheduling or hook mechanisms (guide 06) for this.

- Hand-rolled background pollers die silently when the VM restarts or gets replaced. A watcher that lives inside the runtime's job system survives and reports.
- The watcher also watches for its own failure mode: if checks stop happening, that fact surfaces instead of masquerading as a quiet job.

### 3. A single source of truth for status

One place records the job: its ID, where it runs, where the marker will land, who owns it, and its current state. A status line in the project's canonical file, a job ledger, a tracked item — the form matters less than the singularity.

- Every status question gets answered from that record, and the record changes only when the marker or the platform's own status says so.
- Chat memory is not the record. Conversations compact, fork, and end; the record stays.

## The rules

1. **A dead watcher is not "still running".** A vanished process plus no marker means one thing: the state is unknown. Report it as stalled or unknown, then check the job at its platform. Never translate silence into progress.
2. **A notification is a trigger, not a result.** Webhook-style completion signals and watcher wake-ups tell you to look. Open the marker and read the result itself before reporting anything. A job that died before sending its signal stays silent, which is exactly why the watcher in the triple polls independently of any signal.
3. **Verify the result itself before reporting.** Open the report. Check the headline numbers against the artifact. A marker that says "done" over an empty output folder is a failed job with good paperwork.
4. **Tear the watcher down at completion.** Once the outcome is verified and reported, stop the checks. A watcher left running spends resources announcing a settled fact.
5. **Scope the set to jobs that need it.** Work that returns its result directly to the conversation — subagents, browser tasks, scheduled jobs inside the platform — already delivers completion on its own. The triple is for jobs outside that delivery path: external compute, other machines, third-party services.
6. **Record three states separately.** In the source of truth, track *process exited*, *artifact present*, and *verification passed* as distinct states — they fail independently. Before reporting, check each acceptance criterion as four fields: target artifact, check performed, result, and the reason for anything left unverified.
7. **Delegate by capability tier, and resume honestly.** High-cognition work — design, judgment, evaluation — belongs to the top capability tier; exploration, routine steps, and bounded subtasks belong to lower-cost help. Delegation is a means, not a goal: if the handoff costs more than the work, do it directly. Write these rules by tier, never by a fixed model name. And when resuming a delegated session, restate the intended model or tier explicitly — a resume that silently restarts on a platform default is a downgrade nobody chose.

## Launch checklist

Write these into the job's instructions before it starts:

- [ ] Job ID and the platform or machine it runs on
- [ ] Marker path and what the marker must contain
- [ ] Watcher: mechanism, interval, and which conversation it wakes
- [ ] Watcher expiry: for a project-scoped watch, its TTL (date or closing condition) and the teardown step in the project's closeout — standing watches are exempt (guide 06)
- [ ] Source of truth: where the status record lives
- [ ] Stop condition: what ends the job early, and who may end it
- [ ] The reporting rule: verify the marker's contents first, then report

## What good looks like

A training job launches at night with all six checklist items in place. At 03:00 the marker lands; the watcher wakes the agent; the agent opens the report, confirms the metrics match the output files, records the outcome in the source of truth, stops the watcher, and reports in the morning with the verified numbers. The human's only job was sleeping.
