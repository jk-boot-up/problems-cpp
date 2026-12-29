#include "../src/four_sum_ii.hpp"

#include "check.hpp"

static FourSumII solution;

TEST(examples) {
    expectEqual(2, solution.fourSumCount({1, 2}, {-2, -1}, {-1, 2}, {0, 2}));
    expectEqual(1, solution.fourSumCount({0}, {0}, {0}, {0}));
    expectEqual(16, solution.fourSumCount({0, 0}, {0, 0}, {0, 0}, {0, 0}));
    expectEqual(0, solution.fourSumCount({1}, {1}, {1}, {1}));
}
