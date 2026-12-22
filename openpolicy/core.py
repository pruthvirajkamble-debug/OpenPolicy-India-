"""Pure, dependency-free policy assessment functions."""

import csv
import math
from pathlib import Path


def number(value, label):
    try:
        result = float(value)
    except (ValueError, TypeError) as exc:
        raise ValueError(f"{label} must be numeric") from exc
    if not math.isfinite(result):
        raise ValueError(f"{label} must be finite")
    return result


def _rows(path, columns):
    with Path(path).open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames is None or set(reader.fieldnames) != set(columns) or len(reader.fieldnames) != len(columns):
            raise ValueError(f"{path}: expected columns {', '.join(columns)}")
        result = []
        for line, row in enumerate(reader, 2):
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"{path}, line {line}: wrong number of fields")
            cleaned = {key: value.strip() for key, value in row.items()}
            if not any(cleaned.values()):
                continue
            if not all(cleaned.values()):
                raise ValueError(f"{path}, line {line}: blank required field")
            result.append(cleaned)
    if not result:
        raise ValueError(f"{path}: no data")
    return result


def weighted_scores(criteria, options):
    """Return ranked score dictionaries; scales: nonnegative weights and 0–5 scores."""
    if not criteria or not options:
        raise ValueError("At least one criterion and option are required")
    weights = {name: number(value, f"weight for {name}") for name, value in criteria.items()}
    if any(w < 0 for w in weights.values()):
        raise ValueError("Weights cannot be negative")
    maximum = max(weights.values())
    if maximum <= 0:
        raise ValueError("At least one weight must be positive")
    # Scale weights first to avoid overflowing their sum.
    weights = {name: w / maximum for name, w in weights.items()}
    total = sum(weights.values())
    results = []
    for option, scores in options.items():
        if set(scores) != set(weights):
            raise ValueError(f"{option}: scores must match all criteria exactly")
        values = {name: number(value, f"score for {option}/{name}") for name, value in scores.items()}
        if any(not 0 <= value <= 5 for value in values.values()):
            raise ValueError(f"{option}: every score must be between 0 and 5")
        weighted = sum((weights[name] / total) * values[name] for name in weights)
        results.append({"option": option, "score_out_of_5": round(weighted, 6)})
    results.sort(key=lambda row: (-row["score_out_of_5"], row["option"]))
    for index, row in enumerate(results):
        row["rank"] = results[index - 1]["rank"] if index and row["score_out_of_5"] == results[index - 1]["score_out_of_5"] else index + 1
    return results


def score_files(criteria_path, options_path):
    criteria = {}
    for row in _rows(criteria_path, ["criterion", "weight"]):
        name = row["criterion"]
        if name in criteria:
            raise ValueError(f"Duplicate criterion: {name}")
        criteria[name] = row["weight"]
    options = {}
    for row in _rows(options_path, ["option", "criterion", "score"]):
        scores = options.setdefault(row["option"], {})
        if row["criterion"] in scores:
            raise ValueError(f"Duplicate option/criterion: {row['option']}/{row['criterion']}")
        scores[row["criterion"]] = row["score"]
    return weighted_scores(criteria, options)


def progress(baseline, target, actual):
    """Descriptive target progress; None if baseline equals target."""
    a, b, c = (number(v, "indicator value") for v in (baseline, target, actual))
    if a == b:
        return None
    scale = max(abs(a), abs(b), abs(c))
    denominator = (b / scale) - (a / scale)
    if denominator == 0:
        raise ValueError("Baseline and target are too close relative to actual")
    result = ((c / scale) - (a / scale)) / denominator * 100
    if not math.isfinite(result):
        raise ValueError("Progress is outside the supported numeric range")
    return round(result, 6)


def monitor_file(path):
    rows = _rows(path, ["indicator", "unit", "baseline", "target", "actual"])
    seen = set()
    results = []
    for row in rows:
        name = row["indicator"]
        if name in seen:
            raise ValueError(f"Duplicate indicator: {name}")
        seen.add(name)
        baseline, target, actual = (number(row[key], f"{name}/{key}") for key in ("baseline", "target", "actual"))
        pct = progress(baseline, target, actual)
        status = "no change target" if pct is None else ("target met" if pct >= 100 else ("regressed" if pct < 0 else "below target"))
        results.append({"indicator": name, "unit": row["unit"], "baseline": baseline, "target": target, "actual": actual, "progress_percent": pct, "status": status})
    return results
