#include "../src/minimum_falling_path_sum.hpp"

#include "check.hpp"

static MinimumFallingPathSum solution;

TEST(examples) {
    expectEqual(13, solution.minFallingPathSum({{2, 1, 3}, {6, 5, 4}, {7, 8, 9}}));
    expectEqual(-59, solution.minFallingPathSum({{-19, 57}, {-40, -5}}));
    expectEqual(7, solution.minFallingPathSum({{7}}));
}
