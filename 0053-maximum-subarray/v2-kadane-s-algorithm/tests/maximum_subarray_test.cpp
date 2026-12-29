#include "../src/maximum_subarray.hpp"

#include "check.hpp"

static MaximumSubarray solution;

TEST(classic) { expectEqual(6, solution.maxSubArray({-2, 1, -3, 4, -1, 2, 1, -5, 4})); }

TEST(allNegative) { expectEqual(-1, solution.maxSubArray({-3, -1, -2})); }

TEST(wholeArray) { expectEqual(23, solution.maxSubArray({5, 4, -1, 7, 8})); }
