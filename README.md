# Payment take rate model

## Visual analysis

![Scenario analysis](scenario-chart.svg)

Fictional volume and basis point assumptions in analysis.py.

[Calculation code](analysis.py)


Explore a hypothetical processor's net revenue as volume and pricing change.

## Run
Run python3 analysis.py.

## Method
Net revenue equals volume times basis points divided by 10,000. At $1bn and 10 basis points the result is $1m. At $1.2bn and 7 basis points it is $0.84m. Volume growth can coexist with lower revenue.

## Limits
Inputs are fictional. Processing costs, losses and adjacent product revenue are excluded. [Stripe's public update](https://stripe.com/newsroom/news/stripe-2025-update) provides context on volume only.

## Research interpretation

**Working view.** Volume growth can be outweighed by lower net pricing.

**Evidence and calculation.** Moving from 1bn at 10 basis points to 1.2bn at 7 basis points reduces net revenue from 1m to 0.84m despite 20% volume growth.

**Counterargument.** The model omits processing costs and adjacent product revenue, so net revenue is not profit.

**Decision and monitoring.** Track realized take rate and contribution margin by merchant cohort before attributing growth to volume.
