#include "../src/spiral_matrix.hpp"

#include "check.hpp"

static SpiralMatrix solution;

TEST(square) { expectEqual({1, 2, 3, 6, 9, 8, 7, 4, 5}, solution.spiralOrder({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}})); }

TEST(wide) {
    expectEqual({1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7},
                solution.spiralOrder({{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}}));
}

TEST(singleColumn) { expectEqual({1, 2, 3}, solution.spiralOrder({{1}, {2}, {3}})); }
