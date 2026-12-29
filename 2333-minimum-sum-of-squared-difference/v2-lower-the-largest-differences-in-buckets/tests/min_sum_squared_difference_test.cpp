#include "../src/min_sum_squared_difference.hpp"

#include "check.hpp"

static MinSumSquaredDifference solution;

TEST(examples) {
    expectEqual(579LL, solution.minSumSquareDiff({1, 2, 3, 4}, {2, 10, 20, 19}, 0, 0));
    expectEqual(43LL, solution.minSumSquareDiff({1, 4, 10, 12}, {5, 8, 6, 9}, 1, 1));
    expectEqual(0LL, solution.minSumSquareDiff({1, 2}, {5, 5}, 1000000000, 1000000000));
    expectEqual(9999800001LL, solution.minSumSquareDiff({100000}, {0}, 1, 0));
}
