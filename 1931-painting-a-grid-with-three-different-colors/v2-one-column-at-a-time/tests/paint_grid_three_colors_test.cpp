#include "../src/paint_grid_three_colors.hpp"

#include "check.hpp"

static PaintGridThreeColors solution;

TEST(examples) {
    expectEqual(3, solution.colorTheGrid(1, 1));
    expectEqual(6, solution.colorTheGrid(1, 2));
    expectEqual(580986, solution.colorTheGrid(5, 5));
    expectEqual(18, solution.colorTheGrid(2, 2));
    expectEqual(246, solution.colorTheGrid(3, 3));
}
