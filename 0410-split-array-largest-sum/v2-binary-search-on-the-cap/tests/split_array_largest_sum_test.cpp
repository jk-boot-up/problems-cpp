#include "../src/split_array_largest_sum.hpp"

#include "check.hpp"

static SplitArrayLargestSum solution;

TEST(examples) {
    expectEqual(18, solution.splitArray({7, 2, 5, 10, 8}, 2));
    expectEqual(9, solution.splitArray({1, 2, 3, 4, 5}, 2));
    expectEqual(4, solution.splitArray({1, 4, 4}, 3));
    expectEqual(0, solution.splitArray({0}, 1));
    expectEqual(32, solution.splitArray({7, 2, 5, 10, 8}, 1));
    expectEqual(10, solution.splitArray({7, 2, 5, 10, 8}, 5));
}
