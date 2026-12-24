---
name: interactive-marketing
description: Specify an interactive marketing walkthrough, calculator, assessment or decision tree that teaches a buyer something useful. Use for state changes, branching logic, data boundaries and test cases before implementation.
---

# Interactive marketing

Kotler owns the customer decision and handoff. Rand can translate approved requirements into a prototype within the brand and asset gates. Apply the [commercial decision rules](../../contracts/marketing-foundations.md). Until positioning is locked, keep the exercise with the planning owner. Use internal result descriptions instead of customer copy pending an approved Strategy Pack and voice rules. A specification grants no permission to implement, deploy or instrument.

## Choose the decision

Identify the visitor's question, what they can learn through a choice, and the related service. Inventory reusable components and distinguish tested behavior from inferred architecture. If the same result follows every choice, recommend a [static resource](../lead-magnet-studio/SKILL.md). Do not assume a public demo connects to a live account.

## Write a runnable paper walkthrough

1. State the starting information, allowed inputs and success condition. Prefer supplied fictional records and local choices over collecting real details.
2. Give each state an ID. For every action list preconditions, visible evidence, destination ID, remaining uncertainty and allowed side effects. Distinguish a decision made by the visitor from a simulated system response. Keep inconclusive results available. Show why each branch differs.
3. Specify how to go back, restart, decline contact and recover from a missing input. Revoke stale results when earlier answers change. Prevent a share or send action from happening during a demo. For calculators show units, formulas, bounds and rounding.
4. End with a useful next step even when the visitor leaves. Offer help only where it fits the result. Distinguish the observed current contact route from any proposed change. A score or simulation cannot establish a real account's status.
5. List proposed data fields, purpose, destination, retention, access and deletion or reset behavior. Label unknown infrastructure. For an offline exercise, say what stays in the session. Keep optional analytics separate from contact and avoid recording sensitive values, identities or free text.

## Deliver and exercise the design

Return the state table, result descriptions or authorized copy, data map, approval dependencies and an acceptance table. Trace one ordinary path, one uncertain or conflicting case and a reset or correction. Check each destination exists, each reachable state has a way out and the result matches the available evidence. Report expected versus observed for paper tests separately from device tests. Hand implementation a reproducible scenario and a way to disable the experience without breaking access to help.
