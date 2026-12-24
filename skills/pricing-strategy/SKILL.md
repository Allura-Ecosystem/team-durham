---
name: pricing-strategy
description: Evaluate fees, margins and pricing models for a defined offer. Use for cost floors, package comparisons, sensitivity to scope changes and price research before quoting.
---

# Pricing strategy

Aaker owns the recommendation. Use Tufte's evidence for cost and demand when available. Apply the [commercial decision rules](../../contracts/marketing-foundations.md).

## Price one delivery unit

Use the [offer boundary](../offer-architecture/SKILL.md) or establish it provisionally. Identify the currency, billing period, quantity, delivery time by role, loaded costs, direct fixed expenses, percentage fees, applicable commission basis and target margin. Flag missing inputs individually. Never silently set an unknown fee or labor cost to zero.

Compare a fixed scope with a time-based or phased alternative. Choose based on who bears uncertain effort. A sample competitor price, salary, ad bid or prospect budget is context. It cannot substitute for delivery costs, an agreed fee or willingness to pay.

For a single unit with percentage charges on the same pretax selling price, use the optional [floor calculator](scripts/floor.py) with explicit inputs. Example with fictional currency units:

```sh
python3 scripts/floor.py --cost 320 --charges 0.10 --margin 0.25
```

Run from this skill's directory if permitted, or calculate directly. Cost includes delivery labor and fixed costs per unit. Add only proportional charges on that price. The minimum price is cost divided by (1 − charges − margin), rounded up to the currency increment. The helper assumes hundredths. Reject negative inputs and a nonpositive denominator. Model tiered, profit-based or flat commissions separately. Never confuse margin with markup.

## Return a pricing decision

Show inputs and provenance, formula, break-even, target floor, and a downside case with changed effort or volume. Recompute the resulting margin at any proposed sale price. Explain what capacity or demand evidence would invalidate the model. If inputs are missing, supply the symbolic calculation and the shortest list of decisions needed. Label any illustrations as synthetic.

Recommend a buyer conversation or comparison that can establish willingness to pay. Identify who can approve fees, discounts and commissions. Keep internal cost details out of buyer-facing copy. A calculated floor carries no authority to quote.
