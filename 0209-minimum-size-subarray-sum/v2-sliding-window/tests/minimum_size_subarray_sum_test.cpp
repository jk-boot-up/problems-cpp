#include "../src/minimum_size_subarray_sum.hpp"

#include "check.hpp"

static MinimumSizeSubarraySum solution;

TEST(example1) { expectEqual(2, solution.minSubArrayLen(7, {2, 3, 1, 2, 4, 3})); }

TEST(singleElementSuffices) { expectEqual(1, solution.minSubArrayLen(4, {1, 4, 4})); }

TEST(impossible) { expectEqual(0, solution.minSubArrayLen(11, {1, 1, 1, 1, 1, 1, 1, 1})); }
