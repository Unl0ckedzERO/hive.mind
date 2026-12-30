<!-- Source: pstack v0.15.51 by Lauren Tan (canonical cursor/plugins/pstack, skills/show-me-your-work; harness-adapted mirror backnotprop/pstack, cloned Dec 26, 2026), MIT License, Copyright (c) 2026 Lauren Tan. Adopted 2026-12-26 at Jason's approval (deferred-skill trial, ~/workspace/pstack-tests/REPORT.md). Invoke-only. Adaptations: YAML frontmatter moved to skill.yaml; scripts/log.sh and references/decision-log-template.tsv copied alongside; plain-language and encode-in-structure principle references inlined as summaries; transcript-audit paths adapted to this system's session/memory records (this run's own records only, never other chats); cross-model trail review gated by blast radius instead of mandatory on every run; committing the log bounded by granted authority and a no-secrets rule for log cells. Jason's guardrails override this skill where they conflict: approval gates stay (no autonomous merge, spend, send, publish, or dispatch; dispatch remains OFF where pinned), and outward-facing actions need his explicit approval. -->

# Show me your work

Keep a reviewable decision trail for long-running or unattended work. Invoke-only. Use for discovery sprints, batch runs, and any run Jason reviews after stepping away. Cheap enough to keep on every long run; the expensive part, cross-model review, is gated by blast radius below.

Keep one canonical log.

## The format

A single TSV file, one row per decision. Cells stay single-line. Evidence is a pointer, not prose.

Copy `references/decision-log-template.tsv` (the header row, beside this skill at `~/workspace/custom-skills/show_me_your_work/references/`) to start a clean log. Columns:

- **ts.** ISO8601 timestamp.
- **phase.** The phase or workstream.
- **decision.** What was chosen or done, one line.
- **why.** The reason in plain words. If a principle drove it, say it plainly, not as a jargon tag.
- **evidence.** A link or path that proves it: commit SHA, PR number, `file:line`, or an artifact, trace, or screenshot path. Never a paragraph.
- **result.** The outcome or predicate state: `tests green`, `reverted`, `pixel-diff 0`, `INCONCLUSIVE`, `open`.

An example, plain-spoken so a reviewer reads it at a glance.

```
ts	phase	decision	why	evidence	result
2026-05-24T09:02:00Z	frame	counted the work first, about 100 components and roughly 75 hours	wanted to know the size before starting a long run	commit 3a9f1c2	found 5 things to sort out before starting
2026-05-24T09:40:00Z	harness	took screenshots of the old version before changing anything	so we can compare old against new and catch any visual change	scripts/snapshot.sh, baseline/	saved 120 reference screenshots
2026-05-24T11:15:00Z	widget	moved the widget styles over without changing how it looks	keep the change small and the result identical	commit 7c21e0a, pixel-diff 0	looks identical, tests pass
2026-05-24T12:30:00Z	widget	threw out a helper's work because its screenshots were blank	checked the real files instead of trusting its summary	worktree reset	reverted, tightened the instructions for next time
```

## Logging a row

Write each entry the way you'd tell a teammate what you did. Plain words, concrete actions, no AI speak or abstract jargon: say "is" or "has", name the mechanism or the number, one idea per sentence, active voice, the plain word over the fancy one, no filler openers or generic conclusions.

Use the helper `scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>` (beside this skill at `~/workspace/custom-skills/show_me_your_work/scripts/log.sh`). It stamps `ts`, writes the header on first use, strips stray tabs/newlines, and prefixes any cell starting with `=`, `+`, `-`, or `@` with a single quote so generated text cannot become spreadsheet formula execution when a reviewer opens the file. A bare `printf` appending a row works too, but mind those same bytes if cells come from generated or user-supplied text.

Never put secrets in the log: no credentials, tokens, account numbers, or private personal details in any cell, even as evidence. Point at a redacted artifact or describe the check without the value.

Log decision points and checkpoints, not every action: a fork chosen, a unit completed with its verification result, a pivot or revert with its trigger, a blocker surfaced, a gate fixed. For loop runs, one row per iteration. Skip the trivial and self-evident.

A run is one agent session, including its later turns and any summary of it. A pickup, a replacement agent, or a new chat starts a new run. When a run adds to a log that already has rows, its first row has phase `start`, and so does its first row after another run's `start` row. So a run that comes back to a log in a later turn first reads the log's last rows to see whether another run wrote since. A `start` row names the `ts` range of the rows before it that this run did not write, and its evidence names this run, such as its agent or session id. Use phase `start` for nothing else.

One writer at a time: when parallel subagents feed one trail, the coordinator appends their rows, or each subagent keeps its own log file that the coordinator merges by timestamp at the end. Concurrent appends to one file from several agents corrupt the trail's ordering.

## Where it lives

By default the log is a working artifact, not committed. Keep it at `decisions.tsv` in the work dir, or `.audit/<task-slug>.tsv` when several efforts run at once, and leave it out of git. For goal work, the goal's `hidden_files/` directory is the natural home.

Commit it only when the work is ambitious enough that a reviewer needs the trail to trust the result, and only within the commit/PR authority Jason granted for that repo. A committed log is never merged by this skill, and publishing a trail anywhere outward-facing needs his explicit approval.

## Rules

- Append-only. A wrong call gets a new row that supersedes it. Never edit or delete history.
- Prefer evidence produced by committed scripts over hand-made one-offs. When the same check recurs, encode it as a script or test instead of re-describing it in prose; the script is the evidence a reviewer can rerun.

## Audit the log against the run record

At the end of the run, before handing back, check the log told the truth. Audit against this run's own records only: the session's tool outputs and reports in context, the artifacts and files the run produced, git history for commits the run made, and any memory note or workspace record the run itself wrote. If a fuller session transcript for this run is available through the system's own records, use that; do not go searching other chats, other sessions, or unrelated memory to reconstruct the run, and do not read private conversations that are not this run's. If the accessible record is thinner than the log claims, say the audit is limited to what could be checked instead of inventing confirmation.

Walk this run's rows against what actually happened. Each stretch of them begins at one of this run's `start` rows, or at the first row if this run created the log, and ends at the next `start` row of another run:

- Check that every row maps to a real decision or action.
- Check that each row's evidence resolves and shows what the row claims.
- A fork, pivot, or abandoned approach that shaped the work but isn't logged is a gap. Add it.

Correct the log, not the story. The audit never edits or removes a row, even an invented one. When a row records neither a real decision nor a real action, or its claim or evidence is wrong, add a row that supersedes it with what actually happened and a pointer that resolves. This audit does not check rows outside this run's stretches. If this run's own work shows one of them is wrong, supersede it like any wrong call.

## Cross-model review of the trail, gated by blast radius

Self-review is not a substitute for a second model, but a review session on every run is real cost. Gate it by what a wrong or hidden decision in this run could break:

- **Run the cross-model review** when the run touched anything high-blast: irreversible or destructive actions, merges or merge-ready work, money movement or spend, sending or publishing, dispatch or autonomy widening, security or credential handling, production or account state, a long unattended run, or work a reviewer must trust without redoing it.
- **Skip it** for low-blast runs: read-only research, drafts, isolated-branch experiments with green gates, and short supervised work Jason watched happen. The end-of-run audit above still runs; it is not optional.

When the review runs, spawn a subagent on another vendor's model than the one that did the work, where available. The subagent reads the audit trail and this run's record (same scope limits as the audit: this run only, no other chats), then flags what Jason should pay attention to. Not a redo of the work, a scan for what's suboptimal or risky. Pick the reviewer's reasoning level for the job; a trail scan rarely needs the top tier.

- Decisions logged with weak or absent evidence.
- Verification steps skipped or claimed without proof in the record.
- Choices that look risky in hindsight (premature, scope-creeping, papering over a symptom).
- Gaps Jason would otherwise miss on a casual skim.

Every reply for a run that produced a trail ends with an "Attention" section. When the review ran, lead with the reviewer's model on its own line (`reviewed by <model>`), then list each flag pointing to specific rows or moments; "No flags" is a valid value, the model name is not. When the review was gated out, the Attention section says so in one line with the blast-radius reason (`cross-model review skipped: low blast, <reason>`) and lists any flags the self-audit raised, or "No flags".

## Reviewing the trail

Read top to bottom, follow the evidence pointers, spot-check. GitHub renders a committed TSV as a table. `column -s$'\t' -t decisions.tsv` renders it in a terminal.

## Composing this skill

Other skills route their audit trail here instead of inventing one. Reference it by name and let it own the format. Don't restate the columns.
