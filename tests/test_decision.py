from math import isclose

import pytest

from src.ml.decision import allocate_from_quantiles, optimal_quantile


def test_optimal_quantile_reflects_asymmetric_costs():
    assert isclose(optimal_quantile(9, 1), 0.9)


def test_allocation_interpolates_and_clips():
    assert isclose(allocate_from_quantiles([0.0, 10.0, 20.0], 0.75), 15.0)
    assert isclose(allocate_from_quantiles([0.0, 10.0, 20.0], 1.0, capacity=12), 12.0)


def test_invalid_inputs_are_rejected():
    with pytest.raises(ValueError):
        optimal_quantile(0, 0)
    with pytest.raises(ValueError):
        allocate_from_quantiles([1.0, 0.0], 0.5)
