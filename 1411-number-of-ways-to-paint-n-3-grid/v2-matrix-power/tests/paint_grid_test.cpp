#include "../src/paint_grid.hpp"

#include "check.hpp"

static PaintGrid solution;

TEST(examples) {
    expectEqual(12, solution.numOfWays(1));
    expectEqual(54, solution.numOfWays(2));
    expectEqual(246, solution.numOfWays(3));
    expectEqual(30228214, solution.numOfWays(5000));
}
