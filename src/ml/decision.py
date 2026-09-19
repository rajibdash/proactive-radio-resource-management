"""Decision utilities for asymmetric-cost PRB allocation."""

from __future__ import annotations

from collections.abc import Iterable


def optimal_quantile(under_provisioning_cost: float, over_provisioning_cost: float) -> float:
    """Return the continuous newsvendor quantile implied by two costs."""
    if under_provisioning_cost < 0 or over_provisioning_cost < 0:
        raise ValueError("costs must be non-negative")
    total = under_provisioning_cost + over_provisioning_cost
    if total <= 0:
        raise ValueError("at least one cost must be positive")
    return under_provisioning_cost / total


def allocate_from_quantiles(
    quantile_forecasts: Iterable[float],
    q: float,
    capacity: float | None = None,
) -> float:
    """Select a forecast quantile and optionally enforce a capacity bound.

    ``quantile_forecasts`` must be ordered from lower to higher quantile.
    Linear interpolation is used between adjacent entries.
    """
    values = list(quantile_forecasts)
    if not values:
        raise ValueError("at least one forecast is required")
    if not 0 <= q <= 1:
        raise ValueError("q must be in [0, 1]")
    if any(value < 0 for value in values):
        raise ValueError("demand forecasts must be non-negative")
    if any(left > right for left, right in zip(values, values[1:])):
        raise ValueError("forecasts must be ordered")
    if capacity is not None and capacity < 0:
        raise ValueError("capacity must be non-negative")

    if len(values) == 1:
        result = values[0]
    else:
        position = q * (len(values) - 1)
        lower = int(position)
        upper = min(lower + 1, len(values) - 1)
        fraction = position - lower
        result = values[lower] + fraction * (values[upper] - values[lower])
    return min(result, capacity) if capacity is not None else result
