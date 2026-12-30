<!-- Adapted 2026-12-26 at Jason's approval from AidenJohnston/reel-studio @ c07939d (MIT; review: ~/workspace/reel-verdicts/DgPEpaRxLoC/review.md). Invoke-only. Adaptations: MVES method paraphrased, no doctrine/ files adopted (paid-course IP, Jason not a member); Vyra MCP removed (third-party cloud editor; assemble locally with ffmpeg or hand off build.md); upstream music-licensing stance rejected (only licensed/platform-cleared audio in published work; commercial tracks are reference-only); never-post rule kept and bound to Jason's approval gates; fictional-brand/AI-disclosure constraints from the ad-creative lane apply. Jason's guardrails override this skill where they conflict. -->

# Reel Editing SOP

Use when talking-head or product footage exists and a finished short-form reel (9:16) is the deliverable: Jason's own content or a client ad batch. Invoke-only.

Priority order, always: **pacing > b-roll > captions > effects.** A tight reel with zero b-roll beats a gorgeous one that drags.

## Division of labor
- Jason (or the client) does the content cull: which fumbles, rambles, redundant beats die. Only they can hear that.
- Telos does the mechanical pass: dead space, b-roll, captions, music, timing.
- Checkpoint after the trim, before overlays. Record kept source-spans in build.md before touching anything else, so the content cut survives any tooling failure.

## Order of operations (same every reel)
1. **Rough cut.** Footage in order; trim setup, false starts, tangents, flub takes entirely.
2. **Kill dead space on data, not guesswork.** Run ffmpeg `silencedetect` (noise floor ~-30dB, min silence 0.3s) over the take; trim to the speech spans, cutting slightly before each pause ends. Consume the span list directly; never hand-retype timestamps. For unscripted takes, transcribe locally (faster-whisper) first to get the spoken spine with timestamps; skim for mis-heard jargon before it becomes captions.
3. **Frame/scale.** 9:16 canvas; horizontal b-roll fills center-anchored (crop sides), never letterboxed, never rotated to fake vertical. Face centered, eyes top third; keep top/bottom UI dead zones clear.
4. **B-roll.** Each clip at most once. Match clip to the word being said, synced to actual caption/word timing, starting ON its word. Interleave b-roll and face across the whole reel (~50-60% b-roll, no stretch over 7-8s of either, final stretch not pure talking head). Confessional/intimate pieces protect face-time instead. Opening: face readable within ~3s, never covered by text or a card; face-hold or hyper-cut both fine. Dense visuals (chart/list) hold while the VO names each row; reveal on the named word, one idea at a time. Real stills (logo/screenshot) only when rights allow; in the ad-creative lane, fictional brands only, no real logos or likenesses. Explainer animations only for honest gaps, never decorative filler. Mute b-roll audio.
5. **Captions.** 2-3 words, single line, auto-timed from word timestamps. Captions are the topmost layer, above all b-roll; prove by track/layer structure, not a single frame grab. Opening hook text at top of frame over the face, not covering it. Lift captions above dense cards. Every AI-generated piece carries visible AI disclosure per the disclosure checklist.
6. **Music + sound design.** Sync early, before fine-cutting. Low bed under voice (~11-15%), gentle swell on the payload turn, fade to zero, never bury the VO. Published work uses only licensed or platform-cleared audio; downloaded commercial tracks are reference/scratch only. Sound design (whooshes/impacts/risers synced to effects) is where AI spots most often read cheap; give it real attention once client work starts. Buy-later candidate (Jason agreed 2026-12-26, not now): Ocular Sounds Complete Collection ~$269.95 one-time, lifetime commercial license, unlimited client projects; trigger = first paying client batch. Free CC0 libraries cover spec work until then. Layering method (mined 2026-12-26, Mik Lee game-audio tutorial): one perceived sound = stacked layers, each with a job: transient (punch/attack), tonal (excitement/anticipation, risers), texture/physical (what is literally seen), sub (weight), ambience (depth/space). Build peak moments to fill the frequency range; use compression to control dynamic range and saturation for density within loudness limits. Apply per effect hit (pop-in, wipe, lyric pop), scaled to the piece: a coffee spot needs transient+texture+ambience, not a game-trailer stack.
7. **Review the render.** Run the `reel_review_rubric` skill on the exported file; feed the re-cut list back into steps 1-6 until it passes. Final judgment and posting stay with Jason.

## Output: build.md
Always write a build.md beside the reel: source footage, music + envelope, creator's kept spans, dead-space pass record, opening treatment, timeline table (word @ caption-time -> trim -> b-roll -> caption), layer stack top-to-bottom, clip-used-once list, gaps flagged. The edit must be reproducible from build.md alone.

## Effects menu (mined 2026-12-26, Will Vail breakdown of an nvision.media clip)
Use sparingly; pacing still outranks effects. Each effect must illustrate the line it lands on.
- **Masking hook**: subject cut out over flashing color fields in the first seconds. Strong opener; in generated spots, prompt the mask/flash look directly rather than compositing.
- **Wipe-the-frame transition**: hand/object wipes across lens into a wide hero shot. Cheap, reads premium.
- **Layer + sound-wave**: stacked copies of the subject with a waveform graphic riding the bass. Music-video energy; waveform is an ffmpeg overlay.
- **Clone effect**: multiple copies of the subject in one frame. Native strength of generated video; hard in live footage without locked-off shots.
- **Inverted silhouette overlay**: silhouette filled with changing background video. Signature shot; doable with a mask + composite, or prompted.
- **Lyric pop**: big words popping on the beat (caption layer, scaled up). Same timing discipline as captions: land ON the word.
- **Slow-mo breather**: one slow shot mid-reel so the fast cuts around it read faster. Contrast is the effect.
- **Handheld movement / inverted shot**: energy and variety without new footage.
- **Closer**: wide walking/hero shot + logo end card. For client work, logo only with rights; spec work uses fictional marks.
- **Flash pop-in + zoom-out reveal**: subject pops in with a flash, then zoom out to show context. Hook first, geography second.
- **Glass text**: translucent/glassy lyric or caption text that shows words without hiding scenery. Caption-layer variant for scenic/product shots.
- **B&W/color contrast cuts**: black-and-white passages so the return to color pops; selective color accent (one red element in a B&W shot) as a focal device. Cheap in ffmpeg, reads intentional.
- **Rotoscope subject vs B&W background**: subject in color cut out over desaturated background (or inverse). Promptable in generated spots; mask composite in live footage.
- **Exclusion-blend silhouette**: silhouette with exclusion blending over the next shot. Transition and effect in one.
- **Texture/grit overlay**: drawn-on textures over clean footage for grittiness; keeps generated footage from reading sterile.
- **Camera-motion separation**: pan + zoom-out inside a shot to create separation before the cut, instead of a hard jump.

## Boundaries
Never post, publish, DM, comment, or schedule anything. Drafts and renders only; Jason approves and posts. No third-party cloud editor uploads of Jason's or clients' footage without his explicit approval.
