<!-- Source: adapted from pstack v0.15.51 `recall` by Lauren Tan (canonical cursor/plugins/pstack; harness-adapted mirror backnotprop/pstack, cloned Dec 26, 2026), MIT License, Copyright (c) 2026 Lauren Tan. Adopted 2026-12-26 at Jason's approval as steal #1 from ~/workspace/pstack-tests/memory-audit.md. Invoke-only.
Adaptations: upstream mines raw Cursor transcripts as the primary store; here Jason's curated memory substrate is primary (memory search, MEMORY.md, topic files, people/group pages, alignment synthesis) and live state is verified through connected sources. Transcript mining is demoted to a deep-resume fallback, never the default store. Upstream session-pickup/automate-me/poteto-mode/unslop references dropped (not adopted; house_voice covers the presentation pass). Thread tags extended with [blocked: reason] and [awaiting Jason] for Jason's lanes. Fan-out reserved for deep resumes, not default.
Jason's guardrails override this skill where they conflict: approval gates stay (no autonomous merge, spend, send, publish, or dispatch; dispatch remains OFF where pinned), and outward-facing actions need his explicit approval. This skill is read-only: it reconstructs and reports; it never acts on what it finds. -->

# Recall Resume Brief

**Before starting or resuming work in a lane, rebuild Jason's recent working context and hand back a tight capsule of where things stand now and what to do next.**

Keep it tight and on-topic. Read only what the in-scope threads need, then stop.

Context lives in two records. The curated memory substrate holds what was done and decided, with provenance: memory search, `~/MEMORY.md`, the topic files under `~/memory/topics/`, people/group pages, and the alignment synthesis. The shared record holds everything that happened around the same work under other names: symptoms that keep being reported, fixes that shipped and got reverted, errors still firing. That second record lives in source control, issues/PRs, email, calendar, and error tracking. A lane with a long tail keeps most of its story there, so don't reconstruct it from memory alone — and don't reconstruct it from raw transcripts either; the curated substrate is primary, transcripts are a fallback for deep resumes only.

1. Classify, then route. One specific prior chat to resume is a pickup, not this. Turning habits into a durable skill is reflect_durability / preference capture, not this. A human-readable summary of past work is a different task. This skill loads working context across recent activity before you act. If Jason already gave a full state capsule (paths, branch, the change), use it and skip the mining.
2. Lock the scope before searching. Pin the window ("recent" is a real range, default the last 7 days), the lane/topic if named, and the workspace/repo (default the active one; never pull another lane's records without being asked). State the scope back. Never quietly turn "all" into "recent N".
3. Search the memory substrate first. Run `muse.memory_search` with 2–3 close phrasings of the lane/topic, then read the relevant topic file and people/group pages in full — summaries compress scope, and scope is where resume errors live. Use `muse.memory_explain` when a claim's provenance or supersession chain matters. Check the alignment synthesis for open repairs touching the lane. Note dates: point-in-time numbers (PR counts, budgets, balances) are as-of their claim date, not current.
4. Sweep the shared record whenever the topic names a feature, file, subsystem, lane, or bug. This is the default, not a judgment call, and "my work on X" does not exempt it. Check the live sources the lane touches — GitHub issues/PRs, email threads, calendar, error tracking — asking of each: what's the current state, what's been tried and didn't hold, and what is still being reported. Read-only only. Null results are findings. Skip an unavailable source and say so. Fold what comes back into the brief. Skip this step only for pure activity recall with no named target ("what did I do this week"), where memory and live state are the entire answer.
5. Verify against live state. Take the PRs, branches, tickets, and commitments the search surfaced and check them where they live (GitHub, email, calendar) before restating them. A memory claim that something is open, merged, sent, or paid is a claim to verify, not a fact to repeat. When the answer hinges on what an agent actually did (tools run, files read, errors hit) and memory doesn't settle it, that is the deep-resume case: say so and mine the relevant transcript regions, citing them — do not make transcript mining the default path.
6. Write the brief to the contract below. Group by thread. Stay on the named topic.

Fan-out (parallel subagents mining slices) is reserved for deep resumes Jason asks for, not the default: it is expensive per use, and the curated substrate usually settles a normal resume. When fanning out, each subagent returns the same schema — topic, Jason's goal, decisions, open threads, struggles and corrections, artifacts — with citations, and raw material stays in the subagents.

## Output contract

Lead with the capsule, then the thread status, then the problems, then the next move. Deeper detail goes below or gets cut.

- **Capsule.** At most 5 bullets. What this work is and where it stands overall.
- **Threads.** One line each, prefixed with exactly one status tag: `[merged #N]`, `[open PR #N]`, `[in flight <branch>]`, `[verified, uncommitted]`, `[reverted #N]`, `[planned, not started]`, `[blocked: <reason>]`, or `[awaiting Jason]`. A thread with no tag is not done yet, so tag it.
- **Problems.** At most 5, the recurring ones. Include the symptoms that keep being reported and any fix that shipped and was reverted, so the next attempt starts where the last one failed.
- **Next move.** The single most useful next action, concrete. If it needs Jason's approval, say so in the line; this brief never executes it.

An adjacent feature or ticket stays out unless it blocks this one. When the capsule and thread lines outgrow a screen, cut detail before you cut threads. Cite memory findings by their citation (file/line or claim) and shared-record findings by their source (PR #, issue, email thread, calendar event). Sanitize private context before any output that leaves Jason's surfaces. Format the finished brief with house_voice when presenting it to Jason.

**Reply:** the brief, to the contract above.
