#include "../src/shift2_d_grid.hpp"

#include "check.hpp"

static Shift2DGrid solution;

TEST(examples) {
    expectEqual({{9, 1, 2}, {3, 4, 5}, {6, 7, 8}}, solution.shiftGrid({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, 1));
    expectEqual({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, solution.shiftGrid({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}, 9));
}
