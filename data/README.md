# Example data and input contracts

Every value in the bundled CSV files is invented for a fictional classroom scenario; the records contain no measured Indian government statistics, real persons or private data.

Inputs must be UTF-8 CSV with a header and the exact columns described below. Quoted commas are supported. Blank rows are ignored. Numeric values must be finite.

| File | Schema | Validation |
| --- | --- | --- |
| criteria.csv | criterion, weight | Unique, nonempty criterion names; nonnegative weights; at least one positive weight. |
| option_scores.csv | option, criterion, score | Each option has exactly one score for each known criterion; all scores in [0, 5]. |
| indicators.csv | indicator, unit, baseline, target, actual | Unique indicator names, nonempty units, three finite numbers in the same unit. |

Criteria are consistently oriented: larger scores are preferred, so for example 5 on affordability means more affordable, not a higher cost. Weights are normalised automatically. Progress is `100 × (actual − baseline) / (target − baseline)`; falling targets are supported. Where baseline equals target, the progress measure is undefined and the toolkit reports N/A. Percentage values may fall below zero or exceed 100; they are not capped.

For real data, retain a separate evidence register giving the publisher, resource URL, release date, retrieval date, geographic scope, indicator definition, collection method, licence and missingness. Do not replace missing data with zero. Check privacy and reuse rights before uploading anything.
