# After Tomorrow　明日之后　/　ORB-01

[Watch and change the assumptions](https://y22t19053.github.io/ark-81-coupled-lattice/2027/orbit/) · [中文互动页](https://y22t19053.github.io/ark-81-coupled-lattice/2027/orbit/?lang=zh) · [Film](starmind.mp4) · [Rows](runs.csv) · [Code](audit.py)

**31 Dec 2026 · My call for 2027 is 1–99 new Starmind AI spacecraft deployed into Earth orbit.** Zero misses. The hundredth misses too. This is a judgment about a launch programme. The model below tests what that judgment changes in a revenue ranking. It does not estimate satellite counts.

## What counts

Use the time of independent orbital deployment in the UTC calendar year 2027. Count each distinct SpaceX spacecraft once, including prototypes explicitly identified as Starmind AI compute spacecraft or a documented direct rename. A satellite that later fails still counts. Exclude launch announcements, failed insertions, ballast, ordinary Starlinks, payloads still attached to a stage and unrelated computing experiments. Operational availability is a separate question.

Use SpaceX mission records, regulatory filings and official orbital catalogues. Reconcile the manifest with deployment evidence and catalogue identifiers where available. Report conflicting counts as bounds. The full supported interval must be inside 1–99 to score a hit. A verified zero or a verified minimum of 100 is a miss. Without sufficient evidence, leave it unresolved. First review on 31 March 2028. Record any later evidence as a dated addendum. ORB-01 is separate from CN27, MR27, FL-01 and the three races.

## Why this range

- [Spaceflight Now, 26 Nov 2026](https://spaceflightnow.com/2026/11/26/fcc-green-lights-spacexs-plan-to-launch-1-million-starmind-data-center-satellites/) reports authorization for up to one million, management targeting Q3 2027 for the first launch and a slow start. A Q3 debut allows **at most** six months of deployments that year. A slip into 2028 is a real way this call fails.
- [NVIDIA](https://blogs.nvidia.com/blog/ian-buck-gtc-dc-26/) names orbital hardware and a 2027 launch plan. This supports taking a debut seriously. It does not confirm a delivered fleet.
- [Aviation Week, 21 Dec 2026, p. 16](https://aviationweek.com/sites/default/files/2026-12/AWST_2026_12-21.pdf#page=16) reports a Bernstein illustration of 25 spacecraft per launch. At that size, four full loads reach 100. I expect a debut and fewer than four such loads. Capacity per flight could differ. The forecast is scored by spacecraft, regardless of launcher or number of flights.

## Where 16,343 came from

The [original loop](https://github.com/y22t19053/ark-81-coupled-lattice/blob/50feeb8e4b5b998a76926e96c7e04f1e77b2e06d/ark_qimen_audit.py#L130-L180) sets Q4 2027 capacity to 13 GW and assigns 22% to orbit. On a like-for-like average compute-payload power basis that implies 2,860,000 kW ÷ [175 kW per AI1](https://www.spacex.com/spacexai/starmind) = 16,342.86 units, rounded up. At the 250 kW peak it would be 11,440. The comparison illustrates scale. It assumes all orbital GW can be compared to that payload specification, without conversion losses, and says nothing about achieved throughput. SpaceX did not announce a target of 16,343.

## Reproduce this test

Use Python 3.10+ in the repository, with the unchanged model from commit 50feeb8. Run the following command from the repository root.

```sh
python3 2027/orbit/audit.py
```

The script verifies the source digest, calls the original model on all 8 × 81 controls, checks the instrumented loop against all of those results and writes [runs.csv](runs.csv) and [grid.json](grid.json). Each group uses the same 81 ordered settings of wage ceiling, spillover, annual churn and terrestrial growth. A lead means the model's Q4 2036 annualized enterprise AI software revenue for SpaceX strictly exceeds each of OpenAI, Anthropic and Google. The comparison uses unrounded numbers. The counts carry no probability weights.

The stress test keeps the market limit, customer response and orbital losses enabled. Multiply only the launch contribution to gross additions, starting with the transition to Q1 2028. The multiplier describes a sensitivity test. Four times the contribution does not prescribe a number of flights.

| 2027 installation path | 1× | 2× | 3× | 4× |
| --- | ---: | ---: | ---: | ---: |
| Original | 0 | 19 | 31 | 42 |
| Pilot, no replacement | 0 | 18 | 30 | 39 |
| Pilot, ground replacement | 0 | 19 | 31 | 42 |

For the pilot use zero orbital power in Q1–Q3, then 25 × 175 kW in Q4. Retain 78% of each original quarterly total as ground capacity. Q4 total becomes 10.144375 GW. The replacement case restores each original total with ground capacity, including 2.855625 GW of additional ground capacity in Q4. It assumes that capacity is available. From Q1 2028 all paths resume the original orbital share rule at 34.2%, a sharp reset. This isolates a first-year shock. It cannot establish a feasible deployment trajectory or prove that grid access determines real market leadership.

At 4× only S37, S64 and S73 lose the lead and all three return with replacement. All three use 10% annual churn and 18% terrestrial growth. At 1× every path scores zero. Substituting 0, 1 or 99 spacecraft for 25 also gives the same pilot counts at all four multipliers. This model cannot distinguish small fleets at this resolution. The amount of total capacity removed is what moves the result.

## Breaking apart the earlier 80 → 11

With both market and tenant controls off, enabling only runtime losses gives 78 leads, only attrition gives 78, and only the divisor on new capacity gives 32. All three together give 11. These effects interact. The radiator fraction reported by the original loop does not itself drive that divisor. Treat the coefficients as assumptions. No flight data were fitted.

## Field guide

- A/B/G mark the market, customer and bundled orbital switches. The loss triplets mark runtime, attrition and build penalty, in that order.
- In the CSV, q4_total_gw is SpaceX capacity at Q4 2027, rounded to three decimals. The final two columns are modeled annualized trillions of USD at Q4 2036. The grid strings are ordered from S01 to S81. A 1 denotes a lead.
- The 3,240 logged rows include repeated controls. There are 81 distinct input cells, run over 40 quarters. The 4× example was selected from the sweep because the scenario count crosses the halfway mark. No historical accuracy claim follows.
- The film uses an original schematic spacecraft, synthetic narration, original score and bilingual captions. The spacecraft illustration is not a flight photograph.
