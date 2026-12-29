#include "../src/min_difference_with_distance.hpp"

#include "check.hpp"

static MinDifferenceWithDistance solution;

TEST(examples) {
    expectEqual(0, solution.minAbsoluteDifference({4, 3, 2, 4}, 2));
    expectEqual(1, solution.minAbsoluteDifference({5, 3, 2, 10, 15}, 1));
    expectEqual(3, solution.minAbsoluteDifference({1, 2, 3, 4}, 3));
    expectEqual(0, solution.minAbsoluteDifference({7}, 0));
}
