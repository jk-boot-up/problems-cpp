#include "../src/unique_subarray_sum.hpp"

#include "check.hpp"

static UniqueSubarraySum solution;

TEST(examples) {
    expectEqual(15, solution.maxSum({1, 2, 3, 4, 5}));
    expectEqual(1, solution.maxSum({1, 1, 0, 1, 1}));
    expectEqual(3, solution.maxSum({1, 2, -1, -2, 1, 0, -1}));
    expectEqual(-5, solution.maxSum({-100, -5, -5}));
}
