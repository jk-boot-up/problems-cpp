#include "../src/combination_sum.hpp"

#include "check.hpp"

static CombinationSum solution;

TEST(example1) { expectEqual({{2, 2, 3}, {7}}, solution.combinationSum({2, 3, 6, 7}, 7)); }

TEST(example2) { expectEqual({{2, 2, 2, 2}, {2, 3, 3}, {3, 5}}, solution.combinationSum({2, 3, 5}, 8)); }

TEST(none) { expectEqual({}, solution.combinationSum({2}, 1)); }
