"""Minimal lib_stat API."""

from math import isfinite
from statistics import mean, stdev


def summarize_replicates(values, *, experiment: str, seed: int, expected: int) -> dict:
    if not isinstance(experiment, str) or not experiment.strip():
        raise ValueError("experiment must be named")
    if type(seed) is not int or seed < 0 or type(expected) is not int or expected < 1:
        raise ValueError("seed must be nonnegative; expected count must be positive")
    observed = 0
    valid = []
    for value in values:
        observed += 1
        if observed > expected:
            raise ValueError("more values than expected replicates")
        if value is None:
            continue
        if type(value) not in (int, float):
            raise ValueError("use a finite number or None for a reported failure")
        try:
            if isfinite(value):
                # Preserve integer precision until after the statistics are computed.
                valid.append(value)
                continue
        except OverflowError:
            pass
        raise ValueError("use a finite number or None for a reported failure")
    try:
        average = float(mean(valid)) if valid else None
        deviation = stdev(valid) if len(valid) > 1 else None
    except OverflowError as exc:
        raise ValueError("summary exceeds numeric range") from exc
    if deviation is not None and not isfinite(deviation):
        raise ValueError("summary exceeds numeric range")
    return {"experiment": experiment, "seed": seed, "expected": expected,
            "observed": observed, "valid": len(valid),
            "failed": observed - len(valid), "missing": expected - observed,
            "mean": average, "sample_sd": deviation}

__all__ = ['summarize_replicates']
