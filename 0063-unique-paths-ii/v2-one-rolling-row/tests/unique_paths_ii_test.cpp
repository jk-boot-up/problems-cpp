#include "../src/unique_paths_ii.hpp"

#include "check.hpp"

static UniquePathsII solution;

TEST(centreObstacle) { expectEqual(2, solution.uniquePathsWithObstacles({{0, 0, 0}, {0, 1, 0}, {0, 0, 0}})); }

TEST(blockedStart) { expectEqual(0, solution.uniquePathsWithObstacles({{1}})); }

TEST(column) { expectEqual(1, solution.uniquePathsWithObstacles({{0, 1}, {0, 0}})); }
