#include "../src/rectangle_area.hpp"

#include "check.hpp"

static RectangleArea solution;

TEST(examples) {
    expectEqual(45, solution.computeArea(-3, 0, 3, 4, 0, -1, 9, 2));
    expectEqual(16, solution.computeArea(-2, -2, 2, 2, -2, -2, 2, 2));
    expectEqual(2, solution.computeArea(0, 0, 1, 1, 2, 2, 3, 3));
    expectEqual(2, solution.computeArea(0, 0, 1, 1, 1, 0, 2, 1));
}
