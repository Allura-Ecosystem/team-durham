---
name: hook-cta-preflight
description: Compare hooks and calls to action before producing marketing videos, posts, carousels, emails or ads. Rank audience fit, test the promise and delivery path, and design controlled comparisons. Use on drafts or existing content. For a live page journey use conversion-optimization.
---

# Hook and CTA preflight

Kotler owns the decision. Apply the [commercial decision rules](../../contracts/marketing-foundations.md). Run before scripting, recording, rendering or buying distribution. For an existing asset, inspect the opening, ending and destination as delivered. Preserve a distinct baseline for each revision. A planning exercise does not authorize creative production or launch.

## Start with the buyer

Use the active project’s authorized evidence and dated Allura search when available. Report unavailable, empty, draft and approved sources separately. Keep client inputs and outcomes out of the shared skill. Reuse the brief, channel, situation, positioning, proof, one desired action and commercial outcome. Without these, report assumptions and hold dependent work. Never substitute a generic benchmark for results.

Identify the buyer’s current alternative, including doing nothing. Compare the actual control and at least one plausible challenger for each stage. Before strategy and voice approval, assess supplied lines or describe internal concepts only. Ogilvy handles approved copy. Mark hypothetical examples, check factual claims and separate them from the facts of any real incident.

## Verify industry use before ranking

When public research is allowed, look for relevant examples before assigning points. Use Exa when available to find original sources. For video, search YouTube and examine actual openings and endings through the player or a timestamped or clearly ordered transcript. Also check the intended distribution channel. Use public category terms only, never private drafts or client records. Respect no-browse requests. If blocked or sparse, mark the finding unverified and proceed with provisional editorial judgment.

Record creator, date, URL, audience, format, evidence inspected, opening device, payoff, CTA and destination. Label a title, thumbnail, description, transcript, spoken line and visible frame separately. Do not infer playback or exact timing from a text excerpt. Prefer same-buyer examples, separate adjacent industries and long-form analogies, and include a weaker or contrary example. Distinguish the hook pattern from the exact wording. A small search sample shows usage only. Claims of prevalence, virality or conversion require comparable denominators and outcomes. Never use reach as proof of leads.

State which hypothesis changed and which stayed uncertain. Keep market precedent separate from editorial points and first-party results. Archive the original ranking before revising the test. Reuse recent source checks only if the audience, channel, offer and decision still match.

## Predict before testing

Score the hook in isolation, then score each CTA against the same buyer and objective. Record a reason for each rating and the evidence that would reverse the ranking. Use 0 for absent or contradicted, 1 for implied or partial, 2 for explicit and credible. Use null when evidence is missing. A missing rating leaves the total unknown. Multiply each weight by rating / 2 and sum. Compare within a stage only. Preserve ties. These editorial points prioritize tests. They are neither probabilities nor measured lift.

| Hook criterion | Weight | Full credit |
| --- | ---: | --- |
| audience | 30 | The buyer recognizes their own role or situation immediately |
| stakes | 25 | The consequence matters to this buyer |
| clarity | 20 | One idea lands in the first frame, line or subject |
| curiosity | 15 | A specific open question earns the next beat |
| payoff | 10 | The body resolves the opening truthfully |

| CTA criterion | Weight | Full credit |
| --- | ---: | --- |
| relevance | 25 | Directly addresses the problem just shown |
| value | 20 | A useful outcome is clear to the buyer |
| specificity | 15 | One action and destination with a clear result |
| ease | 15 | Realistic effort on the intended device and channel |
| urgency | 10 | An authentic reason to act now |
| commercial | 15 | A credible, voluntary next step toward the stated goal |

Check truth, privacy and fit for every candidate. For a CTA also check the promised resource, delivery route and responder. Require proof for each pass. A higher score cannot override a hold. Use na only when truly inapplicable, such as a responder for a self-service action. A nonexistent asset, unsupported claim, unverified inbox, mismatched reward or request for sensitive details blocks that option. Never count a save as a lead. Inspect the pair for continuity and confirm the actual reward matches the ask. Offer a safe self-service fallback and name what must change before retesting.

Use the optional [offline calculator](scripts/preflight.py) with this [example](example.json). Run `python3 scripts/preflight.py example.json` from this directory. Supply one brief and an array of variants. Each rating follows the table keys. Include exact check states and evidence notes. The tool checks arithmetic and declared gates only. Inspect those judgments independently. A shortlist still needs strategy, voice, proof and human approvals.

Set `goal` to `engagement` or `inquiry`. Classify CTA `action` by what the viewer must do. A `request_resource` requires both a real resource and a responder. A direct `contact` can omit resource using `na`. A `download` can omit responder. Only `self_service` can omit both. The last two actions cannot win an inquiry test. Judge fit against the stated outcome. For a guide request, verify a voluntary route to ask for help and track qualification separately. Commercial zero cannot win an inquiry test.

## Decide under uncertainty

When choosing between concepts or committing production resources, run `python3 -B scripts/decision.py example.json` or reproduce the [profile comparison](scripts/decision.py) manually. Record the priorities before scoring. Keep both the original ratings and all disqualifications. For video, compare the opening frame and first spoken beat against educational or demonstration formats as well as industry peers. Label analogies and missing visual evidence.

Compare the balanced hook with buyer recognition and immediate consequence. Compare the balanced CTA with reader utility and qualified inquiry. These are example priorities for an inquiry campaign. For engagement, omit conclusions about commercial optimization. No eligible option means hold. One option is unopposed. A consistent choice can advance to the next private check. If the lead changes or ties, test the competing approaches and explain the tradeoff. Never count a scenario win as a vote or conversion probability.

In a separate file only, model what would change if a specific dependency were resolved. Clearly label every assumption. Keep the real decision and the hypothetical distinct. A blocked route stays blocked until verified. Record the cheapest observation that would disprove the choice.

## Test before spending

1. Rehearse the first frame or line in isolation, then separately the closing card. Use simple text cards and synthetic data. Record what a reader thinks the clip is about, who it is for, what they expect after acting, and where they would go. Inspect the first seconds for any mismatch between spoken words, visuals and captions. Check the reward and try the flow privately only within authority. An internal walkthrough is not audience research.
2. For a proposed blind pretest, randomize order or show one variant per matching reader. Ask for unaided recall before revealing the offer. Define the pass and revision rules in advance. With sparse evidence, report observations and uncertainty. Do not invent participants or send invitations.
3. Compare hooks first with body, CTA, placement, audience, budget and duration fixed. Measure early holds over eligible starts, plus completion as a guardrail. Then hold the opening and body fixed and vary only the CTA. Use attributed unique qualified actions over eligible exposures and record delivered resources, attended calls and paid work separately. For nonvideo, choose a channel-appropriate attention event. Identify the comparison unit, exposure definition, source, window, exclusions, assignment, minimum useful effect and stopping rule. No winner from raw counts, missing denominators, incompatible cohorts, simultaneous changes, repeated peeking or inadequate data.
4. Log predictions before seeing outcomes. Preserve versions, reasons, dissent and unknowns. On follow-up, show observed counts, denominators and uncertainty beside the original predictions. Record misses and what would change next time. Do not tune weights on the same example used to assess them. Keep learning within project authority. No posting, tracking changes, spend, outreach or automatic promotion.

Return the baseline, separate shortlists and holds, one recommended pair or no viable pair, the first failure, next owner and a falsifiable test. Distinguish ready for a private test, revise and hold. Route destination friction to [conversion review](../conversion-optimization/SKILL.md), and missing rewards to [lead magnet planning](../lead-magnet-studio/SKILL.md).

## Optional private cards

Run `python3 -B scripts/cards.py example.json H1 C1 > preview.html` from the skill folder, using a new authorized project output path. Select only safe draft IDs for a moderator to show. Include two IDs per stage for a comparison. The offline [card generator](scripts/cards.py) shows a random line, hides it after three seconds for a hook or five for a CTA, then asks for unaided recall. A self-paced mode is available. The example has one line per stage to demonstrate the mechanics. A held offer can be discussed as a clearly hypothetical concept only. Never use real private data or distribute the preview as a live offer. No answers are collected. Track the anonymous card ID, timing mode and aggregate comprehension manually if authorized. Random assignment can be uneven. Show one version per reader and keep self-paced observations separate. This tests comprehension, not scrolling or purchase intent.
