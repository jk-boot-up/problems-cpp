#include "../src/unique_paths_three.hpp"

#include "check.hpp"

static UniquePathsThree solution;

TEST(examples) {
    expectEqual(2, solution.uniquePathsIII({{1, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 2, -1}}));
    expectEqual(4, solution.uniquePathsIII({{1, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 2}}));
    expectEqual(0, solution.uniquePathsIII({{0, 1}, {2, 0}}));
}
