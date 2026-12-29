#include "../src/spiral_matrix_ii.hpp"

#include "check.hpp"

static SpiralMatrixII solution;

TEST(examples) {
    expectEqual({{1, 2, 3}, {8, 9, 4}, {7, 6, 5}}, solution.generateMatrix(3));
    expectEqual({{1}}, solution.generateMatrix(1));
    expectEqual({{1, 2, 3, 4}, {12, 13, 14, 5}, {11, 16, 15, 6}, {10, 9, 8, 7}}, solution.generateMatrix(4));
}
