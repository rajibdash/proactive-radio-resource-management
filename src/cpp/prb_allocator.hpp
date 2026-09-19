#pragma once

#include <vector>

namespace prb {

// Decision-theoretic quantile from under/over-provisioning costs.
double optimal_quantile(double under_cost, double over_cost);

// Interpolate an ordered quantile forecast and clip it to capacity.
double allocate_from_quantiles(const std::vector<double>& forecasts,
                               double quantile,
                               double capacity);

}  // namespace prb
