#include "../src/two_sum.hpp"

#include "check.hpp"

static TwoSum solution;

TEST(example1) { expectEqual({0, 1}, solution.twoSum({2, 7, 11, 15}, 9)); }

TEST(example2) { expectEqual({1, 2}, solution.twoSum({3, 2, 4}, 6)); }

TEST(duplicates) { expectEqual({0, 1}, solution.twoSum({3, 3}, 6)); }
