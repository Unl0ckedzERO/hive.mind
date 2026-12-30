<!-- Adapted 2026-12-26 at Jason's approval from AidenJohnston/reel-studio @ c07939d (MIT; review: ~/workspace/reel-verdicts/DgPEpaRxLoC/review.md). Invoke-only. Adaptations: breakout-multiplier method kept; Apify Instagram scraping dropped (token-in-URL, ToS gray, paid) in favor of Jason's connected Instagram connector and public sources; research-only/model-don't-copy kept. Jason's guardrails override this skill where they conflict. -->

# Breakout Research

Use for a data-backed read on what is breaking out in a niche on Instagram, ending in a pattern brief Jason can film or build against. Invoke-only.

## The one idea
Rank posts by how far they beat **their own account's median** engagement, not by raw likes. A small account's 13x post is a stronger, more repeatable signal than a big account's biggest post. Breakout multiplier = post engagement / account median engagement over the window. Flag low-n accounts (few posts in window) as soft multipliers, and cap picks per handle so one account cannot dominate.

## Pipeline
1. **Handle list** defines the niche. Jason names it or approves the list; swap handles to re-target, no other change.
2. **Pull posts** through the connected Instagram connector (profiles/posts/comments) or public sources. No third-party scrapers, no token-in-URL services, no spending without Jason's approval. Note handles returning zero posts (private/typo/empty window) rather than silently dropping them.
3. **Rank by breakout multiplier**, top ~15, max ~4 per handle.
4. **Break down each winner**: hook (first line/frame), format, why it worked (comment-gated CTA, named pain + fix, specific-number proof, borrowed authority, relatability), and the one transferable move in Jason's lane. Use captions, media understanding, and frames; downloaded media is research-only.
5. **Write the brief**: pattern synthesis first (3-5 recurring hooks/formats/CTAs, biggest breakouts), per-pick cards with multiplier and post URL, then 2-4 concrete reel ideas in Jason's voice/lane.

## Skeleton extraction (mined 2026-12-26, Connor Sinann faceless-sports reel; lane itself skipped for copyright/reused-content risk)
- **Format-finding metrics**: alongside breakout multiplier, check subs-per-video and videos-to-traction per channel; a format that converts viewers to subs efficiently beats raw views.
- **Skeleton, not words**: from a winner's transcript map hook -> stakes -> beats -> ending; keep the structure, never their wording. Nobody invents formats; they find one and make their own version.
- **Script shape**: hook, stakes, build, twist, abrupt end, plus a loop back to the opening line so rewatches compound. Offer multiple hook options; Jason picks.
- **Three-question hook test** (mined 2026-12-26, Norm S "Scripting Hooks 101"; class funnel skipped): every hook must answer, fast and simply: (1) What am I missing? (curiosity gap not closed until the end), (2) Is this for me? (target signal in the first words/frame: viewer's pains, fears, dreams), (3) Why should I care? (stakes/proof/payoff, as big as possible but believable). Then keep re-answering all three every line; end sentences on mini-hooks. Simplicity is the multiplier: answering is easy, answering simply is the 10x-to-1000x step.
- **Pre-post check**: side-by-side against the best comparable piece in the niche before anything ships (pairs with reel_review_rubric).

## Guardrails
Model the pattern, never lift the asset: hooks, formats, structures only; never republish a post, audio, or exact script. Never post, DM, or contact creators. AI-disclosure and fictional-brand constraints apply to anything derived for the ad-creative lane.
