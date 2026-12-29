#include "../src/minimum_path_sum.hpp"

#include "check.hpp"

static MinimumPathSum solution;

TEST(square) { expectEqual(7, solution.minPathSum({{1, 3, 1}, {1, 5, 1}, {4, 2, 1}})); }

TEST(wide) { expectEqual(12, solution.minPathSum({{1, 2, 3}, {4, 5, 6}})); }

TEST(single) { expectEqual(5, solution.minPathSum({{5}})); }
