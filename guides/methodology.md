# A practical policy analysis method

## 1. Define the decision and scope

State the authority responsible for the decision, the affected population, the timeframe and the existing policy baseline. Separate symptoms (e.g., interrupted journeys during flooding) from hypothesised mechanisms (e.g., inadequate drainage maintenance). Specify what improved outcomes would look like. Avoid choosing an intervention before investigating the problem.

## 2. Gather and appraise evidence

Use a transparent evidence register. Search for official records, survey statistics, independent research and stakeholder perspectives. Record source dates, definitions, units, geography and collection methods. Ask whether missing groups or selection bias could distort conclusions. Triangulate where appropriate; disagreements between credible sources should be preserved and explained.

## 3. Develop feasible alternatives

Include a credible status quo. Consider administrative capacity, financing, operation and maintenance, political and institutional feasibility, and impacts on affected communities. Exclude options that violate binding constraints; do not allow high scores elsewhere to compensate for rights violations or minimum safety requirements. Where a constraint is uncertain, note it and seek appropriate expert advice.

## 4. Use a weighted decision matrix

Choose nonoverlapping evaluation criteria, for example effectiveness, equity, affordability and implementation feasibility. Agree on weights and scoring rubrics before scoring. The basic model is a compensatory weighted sum:

    weighted score = sum(weight_i × score_i) / sum(weight_i)

All weights are nonnegative, with a positive total. Scores range from 0 (least preferred) to 5 (most preferred), so a higher affordability score means a more affordable option. Use comparable score meanings across alternatives.

Example rubric for a feasibility criterion (adapt and define before assessment):

| Score | Interpretation |
| --- | --- |
| 0 | Not feasible under documented constraints |
| 1 | Severe capacity or delivery obstacles |
| 2 | Major unresolved delivery obstacles |
| 3 | Plausible delivery with manageable gaps |
| 4 | Mostly ready with limited gaps |
| 5 | Demonstrated readiness under stated conditions |

A single composite score is only one summary. Retain the unaggregated scores and record the rationale and evidence for every cell. Do not insert zero for unknown or unevaluated scores; obtain the evidence or exclude the criterion from every option, documenting why.

## 5. Test assumptions

Recalculate with equal weights and alternative defensible weight sets. Consider plausible low/high ratings for uncertain cells. If the top-ranked option changes, report the decision as sensitive to assumptions. If two options have equal scores (to six decimals), the software reports a tied rank. The extra display precision is a computational convention, not a measurement-quality claim.

## 6. Plan implementation and monitoring

Distinguish resources (inputs), activities, immediate deliverables (outputs), and changes in conditions (outcomes). Assign a delivery owner, monitoring frequency, an indicator definition and a data source. Identify disaggregation needs and confidentiality safeguards.

For an indicator with baseline B, target T and actual observation A:

    progress (%) = 100 × (A - B) / (T - B)

The formula also works where lower values are desired. A negative result shows movement away from the target; above 100 shows movement past it. If B = T, target progress is undefined. Explain real deviations rather than treating a percentage as the entire story.

## 7. Evaluate, learn and communicate

A before/after change alone cannot establish causality. For a causal claim, consider the relevant counterfactual, comparison design, baseline comparability, confounding, measurement validity and potential unintended effects. Match the method to the feasibility and stakes of the question.

Publish a policy brief that makes values, trade-offs, evidence quality, limitations, dissent and responsibilities clear. Preserve a version of the inputs and code used for each public result, with confidential records excluded.
