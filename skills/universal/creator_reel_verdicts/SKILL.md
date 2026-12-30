# Creator Reel Verdicts

## Read the claim before judging it

- Read the linked post through its platform connector first and extract the exact claim, the named product or strategy, and any price, rate, or result the creator states.

- Separate what the reel shows from what it asserts. A screenshot, a before and after, or a single winning trade is an assertion until an independent source confirms it.

- Name what is missing before researching. Exact rules, total price, eligibility, and refund terms are the gaps that most often decide the verdict.

- When the link will not resolve, try the platform connector, then social search, then the public page in the browser before giving up. If every route says the post is unavailable, say so plainly, invent no verdict, and ask the user to re-share it or name the creator and topic. Offer a logged-in view as an option, not as the only path, since a re-share is usually faster.

## Listen to the actual video when wording decides the verdict

- Treat a platform transcript, such as Instagram media-understanding, as a lead and not as evidence. Speech recognition garbles names and numbers and can drop or flip negations and qualifiers such as unless, never, not, only, and except, which can invert a claim while still reading fluently.

- Listen to the actual audio before quoting a line or resting a verdict on it whenever exact wording decides the outcome, including permissions or guardrails, prices, strategy rules, eligibility, refund terms, and any negation or qualifier. Apply the same check in every lane, not only reel verdicts, to any evaluation built on a transcript of spoken claims.

- Treat a load-bearing transcript line as unverified when the transcript is visibly garbled elsewhere, or when the line contradicts a narrative summary, caption, or other extraction of the same audio. Resolve the contradiction by listening rather than picking the reading that fits the verdict.

- Listen through `browser.browse` on the reel or post URL first, asking for the exact line, the sentences around it, and specifically whether the claim is affirmative or restricted or negated. If that fails, download the media where permitted and transcribe it locally, following the transcribe_recordings skill. Use on-screen captions only as a cross-check, since captions can be auto-generated too.

- Say the wording is unverified when listening is impossible, name the exact line in doubt, and give the verdict conditionally on each reading instead of stating one reading flatly.

## Check the creator and the offer

- Verify the creator is who they claim to be and look for a track record outside their own funnel, such as a real business, published work, or independent reviews.

- Find the actual offer page and read its current price, what is included, recurring charges, and refund window. A rate or discount quoted in the reel is not a standing rate until the offer page confirms it for this user.

- Prefer the direct signup or product page over a comment keyword funnel. The funnel adds a sales sequence and rarely adds information the direct page lacks.

- Check whether the user could build, replicate, or get the same outcome free with tools they already have. Price the artifact itself and the value of supporting the creator separately from the mechanics, since only those two can justify paying for mechanics the user could replicate.

## Test strategy claims properly

- Write the exact entry, exit, sizing, and session rules down before testing. If the exact rules are paywalled or unstated, report the claim as untestable as stated. A nearby variant may still enter the variation family, labeled as a variant and never called a replication.

- Give the test verdict, then start testing a testable strategy claim without asking whether to run it now or queue it. Research direction does not wait for approval. Spending on new data and any real-money exposure still need the user's go-ahead first.

- Preregister the test before running it, including the data range, the cost and slippage assumptions, and the result that would count as success. Preregister variation families the same way, with the dimensions, grid, and selection rule written down before running, and count and report every variant tried.

- Ask what might make the strategy work before closing it. Test its variation family automatically, dig deeper into anything promising, and check combinations with strategies already tracked, since complementary legs can create an edge neither has alone. A basic first test is never passed off as a loss after very little iteration.

- Run the make-it-work checklist before closing a candidate. Cover a different session or horizon, a conditioning filter, a related instrument, the cost structure, the execution assumption, and a regime split. Close it plainly only when that list and the combination check are exhausted, when the gross edge is zero across the whole family, or when the only remaining path needs new data, and name that path plainly.

- Report results after costs, out of sample where the data allows, with trade count and variance beside any headline return. A gross edge that friction consumes is a negative result. A winning variant earns prospective paper tracking only after family-size adjustment and stability checks, so exploring widely never manufactures an edge.

- Translate the result into the stake the user would actually need, including whether the smallest tradable size can meet their risk rule and what ruin or drawdown looks like at that size.

- A lane the user closed by name stays closed until they repost it or a recorded change condition is met. Reposting counts as a fresh idea that gets the full treatment.

## Question the prior verdict

- Record every skip verdict with its reasons and what would change it. When a new reel touches a skipped topic, check each original reason against current facts before restating the verdict, since portability, price, evidence, and the user's own stack all change and quietly expire old reasons. The same expiry applies to remembered access limits, so recheck a claimed inability to read a source before building around it.

- Count repeated exposure. When the same creator or system surfaces a third time from independent sources, such as a reel, a talk, and another creator building on it, treat that repetition itself as a signal to deep-dive even without proof. Repetition from targeted ads alone is weaker evidence, so name the source type before counting it.

- Never give a system or tool a bare skip. Use skip, mine, or test for systems and tools, and let mine always name the steal candidates even when adoption is no. Reserve buy for a product or offer the user would pay for.

- Name the load-bearing assumption before a skip, such as already having the capability, the cost being too high, or the platform being wrong, and check it against the current stack rather than the stack at first evaluation.

- Re-check closed topics against their recorded change conditions on a quarterly rhythm. A met condition reopens the topic without the user having to repost it.

## Give the verdict first

- Lead with the verdict the user can act on. Use skip, mine, buy, or test as the section above defines them, qualified as skip for now or buy later when a trigger below applies, then give the two or three facts that decided it.

- State what would change the verdict, such as a confirmed price, published rules, or a prospective paper record, so a closed topic stays closed until that thing appears.

- When the verdict is buy later or interesting but not now, record the concrete trigger that should resurface it, such as a first paying client or a project reaching a named stage, instead of leaving it as a vague someday. A perpetual discount claim is not a trigger, so verify whether the price actually moves before treating urgency as real.

- When a reel is mainly a new-business idea and the user has said idea supply is not their bottleneck, capture it in their idea bank if they keep one and surface it only on crossover with work they are building, when they are looking for something new, or at a periodic shortlist review. Do not drip new lanes at them between those moments.

- Keep the decision and the purchase separate. A buy verdict still needs the user's go-ahead before any checkout, signup, or spending.

- Explain any jargon the claim relies on in plain words tied to the user's situation when they ask what something means, rather than assuming the term landed.

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for reading the linked reel, the creator profile, and comments.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Route a plain product purchase through the shopping skill once the verdict is buy, so price and stock get verified on a live product page.

- Track a promising strategy prospectively on paper instead of arguing from backtest alone, with the start date and rules fixed in advance and no backfill.

- Queue a claim for later testing only when data, compute, or a spending decision blocks it, and say plainly what it is waiting on rather than asking permission to test it.
