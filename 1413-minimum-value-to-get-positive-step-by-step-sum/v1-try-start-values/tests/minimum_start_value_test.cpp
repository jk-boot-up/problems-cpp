#include "../src/minimum_start_value.hpp"

#include "check.hpp"

static MinimumStartValue solution;

TEST(examples) {
    expectEqual(5, solution.minStartValue({-3, 2, -3, 4, 2}));
    expectEqual(1, solution.minStartValue({1, 2}));
    expectEqual(5, solution.minStartValue({1, -2, -3}));
}
