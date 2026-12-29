#include "../src/subarray_sum_equals_k.hpp"

#include "check.hpp"

static SubarraySumEqualsK solution;

TEST(examples) {
    expectEqual(2, solution.subarraySum({1, 1, 1}, 2));
    expectEqual(2, solution.subarraySum({1, 2, 3}, 3));
}

TEST(negatives) { expectEqual(4, solution.subarraySum({1, -1, 1, -1}, 0)); }
