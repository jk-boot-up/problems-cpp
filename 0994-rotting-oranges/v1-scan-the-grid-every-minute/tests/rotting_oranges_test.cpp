#include "../src/rotting_oranges.hpp"

#include "check.hpp"

static RottingOranges solution;

TEST(examples) {
    expectEqual(4, solution.orangesRotting({{2, 1, 1}, {1, 1, 0}, {0, 1, 1}}));
    expectEqual(-1, solution.orangesRotting({{2, 1, 1}, {0, 1, 1}, {1, 0, 1}}));
    expectEqual(0, solution.orangesRotting({{0, 2}}));
}
