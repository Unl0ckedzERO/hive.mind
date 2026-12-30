<!-- Inspired-by, bounded inversion: original text written for Jason, adopted 2026-12-26 at his approval. Concept credited to Dustin's (d123d) ai-whippers (MIT; snapshot ~/workspace/pstack-tests/dustin-ai-whippers-README.md), whose drivers autonomously push, merge, and restart stalled work. This version deliberately does the opposite half only: it reports stalled/unpushed/unmerged work and never acts on it. No upstream prose copied. Invoke-only. Jason's guardrails override this skill where they conflict: approval gates stay (no autonomous merge, spend, send, publish, or dispatch; dispatch remains OFF where pinned), his per-repo merge authority is unchanged, and outward-facing actions need his explicit approval. -->

# Stalled work reporter

Find work that is finished-but-not-landed or started-but-stalled, and report it with the exact next step each item needs. **Report only.** This skill never pushes, merges, restarts, relaunches, dispatches, or nudges anyone — those actions happen only when Jason separately approves them, under his existing per-repo authority.

## What to check (only surfaces Jason named or that are plainly in scope)

- **Unpushed:** local commits/branches ahead of their remote; dirty working trees with finished-looking changes. Note repo, branch, commit count, age of newest commit.
- **Unmerged:** open PRs that look done (checks green, review approved or awaiting Jason), draft PRs gone quiet, PRs blocked on a decision. Note repo, PR number, state, what it's waiting on, age.
- **Stalled queues/work:** plan queues, watchers, or scheduled jobs that have not advanced when they should have; work items marked in-progress with no recent movement. Respect explicit pause markers — paused on purpose is not stalled; report it as paused, not as a problem.
- **Blocked items:** anything waiting on a named decision, credential, or external reply. Name the blocker and its owner.

Verify before reporting: read the actual remote/PR/job state, not a cached listing or a prior report. "No changes" and "looks done" are claims to check, not facts to relay. If a surface can't be checked, say so plainly instead of implying it's clean.

## Report format

- Lead with the count: "3 items need a decision, 2 are just waiting."
- One line per item: what it is, where, how long it's sat, what exactly unblocks it, and whose move it is (Jason's decision / waiting on X / safe to ignore).
- Separate **needs Jason** from **waiting on others** from **paused on purpose**.
- If nothing is stalled, say that in one line with what you checked — quiet is a valid result, don't manufacture work.
- End with the single most valuable next action, if there is one, as a question for Jason — never as an action already taken.

## Hard bounds

- No autonomous pushing, merging, restarting, relaunching, or dispatching. Ever. Even when the next step looks obvious and safe.
- No creating scheduled drivers/watchdogs from this skill; a recurring version needs Jason's separate approval naming the schedule.
- No contacting collaborators, reviewers, or third parties about stalled items.
- Findings go to Jason (or the lane he named). Routine clean checks don't get broadcast.

## 30-minute check-in deadline for browser-adjacent work (adopted Dec 28, 2026)

Usage-leak audit Dec 27, 2026: errored subagents averaged ~18× the wall time
of completed ones (4 errored agents = 22% of all subagent wall time),
concentrated in browser-adjacent work (Databento portal, Instagram sign-in);
browser tasks averaged 21 min, max 191 min. Jason approved this bound Dec 28.

- Any browser-adjacent subagent or browser task gets a **30-minute check-in
  deadline** from spawn/start. At 30 minutes without completion, it is
  reported as stalled: what it is, how long it has run, last observed
  activity/state, and the exact options (let it run, check in with Jason,
  stop it).
- Report only, consistent with this skill: **never auto-kill, auto-restart,
  or auto-relaunch** a stalled browser-adjacent agent/task without Jason's
  explicit approval. The deadline triggers a report, not an action.
- A task parked in `needs_user` counts as stalled for this report once past
  30 minutes; name what input it is waiting on.
- Quiet, on-track work under the deadline is not reported. One report per
  stalled item per check; do not drip repeats unless state changes.
