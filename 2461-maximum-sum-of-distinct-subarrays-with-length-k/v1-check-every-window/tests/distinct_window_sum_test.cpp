#include "../src/distinct_window_sum.hpp"

#include "check.hpp"

static DistinctWindowSum solution;

TEST(examples) {
    expectEqual(15LL, solution.maximumSubarraySum({1, 5, 4, 2, 9, 9, 9}, 3));
    expectEqual(0LL, solution.maximumSubarraySum({4, 4, 4}, 3));
    expectEqual(9LL, solution.maximumSubarraySum({9, 9}, 1));
    expectEqual(12LL, solution.maximumSubarraySum({1, 2, 1, 5, 6}, 3));
}
