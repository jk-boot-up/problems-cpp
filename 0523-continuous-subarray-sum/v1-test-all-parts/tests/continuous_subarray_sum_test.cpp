#include "../src/continuous_subarray_sum.hpp"

#include <climits>

#include "check.hpp"

static ContinuousSubarraySum solution;

TEST(examples) {
    expectTrue(solution.checkSubarraySum({23, 2, 4, 6, 7}, 6));
    expectTrue(solution.checkSubarraySum({23, 2, 6, 4, 7}, 6));
    expectFalse(solution.checkSubarraySum({23, 2, 6, 4, 7}, 13));
}

TEST(edgeCases) {
    expectFalse(solution.checkSubarraySum({0}, 1));
    expectTrue(solution.checkSubarraySum({0, 0}, 1));
    expectTrue(solution.checkSubarraySum({5, 0, 0, 0}, 3));
    expectFalse(solution.checkSubarraySum({1, 0}, 2));
    expectFalse(solution.checkSubarraySum({1'000'000'000, 1'000'000'000, 1'000'000'000}, INT_MAX));
}
