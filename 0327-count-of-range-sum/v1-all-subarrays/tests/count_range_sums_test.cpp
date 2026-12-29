#include "../src/count_range_sums.hpp"

#include "check.hpp"

static CountRangeSums solution;

TEST(examples) {
    expectEqual(3, solution.countRangeSum({-2, 5, -1}, -2, 2));
    expectEqual(1, solution.countRangeSum({0}, 0, 0));
    expectEqual(0, solution.countRangeSum({2147483647, 2147483647}, -5, 5));
    expectEqual(6, solution.countRangeSum({0, 0, 0}, 0, 0));
}
