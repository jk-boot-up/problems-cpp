#include "../src/making_a_large_island.hpp"

#include "check.hpp"

static MakingALargeIsland solution;

TEST(examples) {
    expectEqual(3, solution.largestIsland({{1, 0}, {0, 1}}));
    expectEqual(4, solution.largestIsland({{1, 1}, {1, 0}}));
    expectEqual(4, solution.largestIsland({{1, 1}, {1, 1}}));
    expectEqual(1, solution.largestIsland({{0}}));
    expectEqual(6, solution.largestIsland({{1, 1, 0}, {1, 0, 1}, {0, 1, 0}}));
}
