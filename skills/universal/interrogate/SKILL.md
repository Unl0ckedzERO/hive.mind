<!-- Source: pstack v0.15.51 by Lauren Tan (canonical cursor/plugins/pstack; harness-adapted mirror backnotprop/pstack, cloned Dec 26, 2026), MIT License, Copyright (c) 2026 Lauren Tan. Adopted 2026-12-26 at Jason's approval (cherry-pick; poteto-mode/setup-pstack/recall/reflect/benny/merge playbooks NOT adopted). Invoke-only. Adaptations: YAML frontmatter moved to skill.yaml. Unadopted arena skill phases inlined (isolated parallel adversaries, coordinator re-verification); in-your-own-words inlined. Report-only: never applies fixes, merges, or posts findings externally without Jason's approval. Jason's guardrails override this skill where they conflict: approval gates stay (no autonomous merge, spend, send, publish, or dispatch; dispatch remains OFF where pinned), and outward-facing actions need his explicit approval. -->

# Interrogate

Adversaries try to break a change or a design. A finding survives only when a run proves it. Report the findings. Do not apply fixes.

## Frame

The scope is what the user names. Otherwise it is the branch diff from its merge base with the base branch, through the working tree. Restate the intent in your own words, from the user's message, the commits, and the PR description. Ask the user when the intent is unclear.

## Fan out

Spawn 2-4 adversary subagents in parallel, each in its own isolated worktree or scratch copy (copy the scope's uncommitted changes into each; adversaries never edit the real tree). Prefer different model families where available; at minimum, fresh context with no access to the author's reasoning. Give each adversary the scope, the intent, and this brief:

> Break this change. Prove each finding with a run against the real code, such as a failing test, a repro script, or command output that shows the wrong behavior. For a design or plan, run a prototype or probe the current tree. Keep repros in your own worktree. Report each finding with a title, the exact command, the output it printed, and the output the intent requires. Leave out anything you did not run. That covers style, naming, structure, and risks that need a future change to matter. No findings is a valid result.

If an adversary produces no output, proceed with the rest and note the dropout.

## Verify

Verify each finding yourself by rerunning its command against the real code. Keep a finding when the output shows the failure and the failure breaks the intent. Drop the rest. Merge findings that share a root cause.

No cross-judging or picking a winner: adversaries find different failures, so the verdict keeps every verified finding, not one adversary's list.

## Output

- **Intent**: the restatement.
- **Findings**: for each verified finding, the command, its output, how it breaks the intent, and the adversaries that found it. Say "no verified findings" when none survive.
- **Dropped**: for each adversary, the count of dropped findings and why.
