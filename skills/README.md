# Shared Skills — agent-wide system (v1, 2026-12-29)

Jason's directive Dec 29, 2026: skills are agent-wide so work is done with the most
efficient coordination; this is part of the agentic system. Some agents keep unique
role skills; universality is the default. Applies to Telos, Dot/Work, Claude Cowork, Duet.

Scope note: Cowork was kept separate Dec 14, 2026 (no integrated queues/workflows).
Jason's Dec 29 override is for **skills universality only** — queues, workflows,
schedulers, and authority stay as they are. Sharing standards does not merge lanes.

## Design
- **Canonical source:** `~/workspace/custom-skills/<name>/SKILL.md` on Telos's VM.
  This bundle is the published snapshot. **Git location (from Dec 30, 2026):
  `Unl0ckedzERO/hive.mind` `skills/` — README.md, MANIFEST.md, CHANGELOG.md,
  `universal/<name>/SKILL.md` full texts for all 26 universal skills.**
  Agents fetch full texts from git; manifest hashes verify them.
- **Versioning:** bundle version + date in MANIFEST header; per-skill identity is its
  sha256-12. A skill changed = hash changed = new bundle version.
- **Sync rule:** edit canonical only → run `check_drift.py` → if drift, refresh bundle
  copies + manifest, bump version, append CHANGELOG.md, push updated texts to hive.mind `skills/` (branch+PR),
  republish manifest to Lab #122.
  Never edit bundle copies directly. Other agents never fork a universal skill silently:
  propose changes via issue/handoff; adopted changes land in canonical first.
- **Role-skill exception:** a skill stays role-specific only when it needs that agent's
  connectors, credentials/session, or personal-lane data (e.g. Telos: doordash_fast_lane,
  databento_portal_pulls, email_summary_freshness). Method/standard skills are universal
  even if one agent uses them most. New skills default universal; role exception must be
  justified in MANIFEST.
- **Independence caveat:** shared skills = shared standards, not shared conclusions.
  Dot/Work keeps independent judgment as reviewer; adopting benchmark/verification/
  interrogate standards makes reviews comparable, it does not make Work agree with Telos.
  Guardrails in each skill (approval gates, no autonomous merge/spend/send/publish)
  bind every agent equally.

## How each agent consumes
- **Telos:** canonical custom-skills directly (invoke-only discipline unchanged).
- **Dot/Work (ChatGPT side):** fetch full texts from hive.mind `skills/universal/<name>/SKILL.md`,
  hash-verified against `skills/MANIFEST.md`. Work cites skill name + hash when a review
  rests on a shared standard.
- **Claude Cowork / Duet:** fetch from the same hive.mind paths where possible; otherwise
  Jason pastes/uploads from git. Re-fetch changed skills on bundle version bump
  (changelog names changed skills only).

## Sync mechanism proposal
Manual republish on change (above) now; optional later, Jason's call: weekly silent
cron running check_drift.py, reporting only on drift. No cron created — scheduler
changes need Jason's explicit approval.
