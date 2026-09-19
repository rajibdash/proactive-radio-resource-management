#include "prb_allocator.hpp"

#include <algorithm>
#include <stdexcept>

namespace prb {

/* what is under_cost and over_cost? it is capacity cost demand to be forecasted. */
 double optimal_quantile(double under_cost, double over_cost) {
    if (under_cost < 0.0 || over_cost < 0.0 || under_cost + over_cost <= 0.0) {
        throw std::invalid_argument("costs must be non-negative and not both zero");
    }
    return under_cost / (under_cost + over_cost);
}

double allocate_from_quantiles(const std::vector<double>& forecasts,
                               double quantile,
                               double capacity) {
    if (forecasts.empty() || quantile < 0.0 || quantile > 1.0 || capacity < 0.0) {
        throw std::invalid_argument("invalid forecast, quantile, or capacity");
    }
    if (!std::is_sorted(forecasts.begin(), forecasts.end()) ||
        std::any_of(forecasts.begin(), forecasts.end(), [](double value) { return value < 0.0; })) {
        throw std::invalid_argument("forecasts must be non-negative and sorted");
    }
    if (forecasts.size() == 1) return std::min(forecasts.front(), capacity);
    const double position = quantile * static_cast<double>(forecasts.size() - 1);
    const auto lower = static_cast<std::size_t>(position);
    const auto upper = std::min(lower + 1, forecasts.size() - 1);
    const double fraction = position - static_cast<double>(lower);
    const double value = forecasts[lower] + fraction * (forecasts[upper] - forecasts[lower]);
    return std::min(value, capacity);
}

}  // namespace prb
