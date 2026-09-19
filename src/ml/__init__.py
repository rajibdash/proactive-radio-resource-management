"""Machine-learning support utilities for proactive PRB allocation."""

from .decision import allocate_from_quantiles, optimal_quantile

__all__ = ["allocate_from_quantiles", "optimal_quantile"]
