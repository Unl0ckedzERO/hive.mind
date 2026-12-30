<!-- Adapted 2026-12-26 at Jason's approval from AidenJohnston/reel-studio @ c07939d (MIT; review: ~/workspace/reel-verdicts/DgPEpaRxLoC/review.md). Invoke-only. Adaptations: rubric paraphrased; Gemini upload engine dropped (no sending Jason/client video to a third-party model without explicit approval; local frame extraction + Telos reading frames instead); pairs with reel_editing_sop. Jason's guardrails override this skill where they conflict. -->

# Reel Review Rubric

Use to critique a rendered short-form reel before Jason sees it as post-ready. The agent that cut it is blind to the render; this pass gives it eyes. Invoke-only.

## Method (local, no uploads)
Extract stills with ffmpeg: dense in the hook window (4fps for 0-8s), sparse after (1fps). Read frames in order against the script/build.md line at each timestamp, plus the transcript and caption timing. Judge the rendered video, not the idea. Every note carries an exact timestamp, ranked by leverage, priority pacing > b-roll > captions > effects.

## Grade in this order
1. **First 4 seconds (highest leverage).** Opening frame sharp and legible? Visuals illustrate the spoken hook in one glance, or random montage? Face on screen and readable within ~3s, not covered by text/card?
2. **Cognitive load.** Any dense visual racing the VO? Named items reveal on their word? One idea at a time?
3. **Visual/word contradiction.** Any b-roll fighting the voiceover (wrong logo, wrong product, opposite meaning)? Flag every one.
4. **B-roll/word sync.** Clips land ON the word they illustrate, not before/after? Any clip adding nothing, or reused?
5. **Captions.** 2-3 words, single line, legible, topmost layer, keyword in first frame, hook text at top not covering face, AI disclosure visible where required. Captions that only transcribe are a missed emphasis opportunity.
6. **Pacing/dead space.** Drag or dead air anywhere? First 5s tight? Back half not pure talking head?
7. **Music/CTA/voice.** Music supports, never buries VO, no loud tail, licensed/cleared only. CTA legible. No claim the brand has not cleared; no fake testimonial framing.

## Output
- One-line verdict: POST-READY (for Jason's approval) or RE-CUT NEEDED, with the single biggest issue.
- Timestamped notes, prioritized: `[mm:ss] what's wrong -> the fix`, tagged with rubric number.
- Ordered re-cut list against build.md when needed.
No praise padding; lead with what to fix. Posting still requires Jason's explicit approval; this skill never publishes.
