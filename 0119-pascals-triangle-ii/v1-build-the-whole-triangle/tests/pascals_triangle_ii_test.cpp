#include "../src/pascals_triangle_ii.hpp"

#include "check.hpp"

static PascalsTriangleII solution;

TEST(examples) {
    expectEqual({1, 3, 3, 1}, solution.getRow(3));
    expectEqual({1}, solution.getRow(0));
    expectEqual({1, 1}, solution.getRow(1));
    expectEqual(1166803110, solution.getRow(33)[16]);
}
