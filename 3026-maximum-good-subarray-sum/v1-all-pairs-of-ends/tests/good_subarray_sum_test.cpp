#include "../src/good_subarray_sum.hpp"

#include "check.hpp"

static GoodSubarraySum solution;

TEST(examples) {
    expectEqual(11LL, solution.maximumSubarraySum({1, 2, 3, 4, 5, 6}, 1));
    expectEqual(11LL, solution.maximumSubarraySum({-1, 3, 2, 4, 5}, 3));
    expectEqual(-6LL, solution.maximumSubarraySum({-1, -2, -3, -4}, 2));
    expectEqual(0LL, solution.maximumSubarraySum({1, 5}, 1));
}
