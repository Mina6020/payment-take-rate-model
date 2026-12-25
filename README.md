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
