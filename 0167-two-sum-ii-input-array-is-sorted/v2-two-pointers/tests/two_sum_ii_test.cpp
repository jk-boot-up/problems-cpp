#include "../src/two_sum_ii.hpp"

#include "check.hpp"

static TwoSumII solution;

TEST(example1) { expectEqual({1, 2}, solution.twoSum({2, 7, 11, 15}, 9)); }

TEST(example2) { expectEqual({1, 3}, solution.twoSum({2, 3, 4}, 6)); }

TEST(negatives) { expectEqual({1, 2}, solution.twoSum({-1, 0}, -1)); }
