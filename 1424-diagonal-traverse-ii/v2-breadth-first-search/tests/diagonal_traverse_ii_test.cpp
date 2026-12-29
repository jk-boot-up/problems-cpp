#include "../src/diagonal_traverse_ii.hpp"

#include "check.hpp"

static DiagonalTraverseII solution;

TEST(examples) {
    expectEqual({1, 4, 2, 7, 5, 3, 8, 6, 9}, solution.findDiagonalOrder({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
    expectEqual({1, 6, 2, 8, 7, 3, 9, 4, 12, 10, 5, 13, 11, 14, 15, 16},
                solution.findDiagonalOrder({{1, 2, 3, 4, 5}, {6, 7}, {8}, {9, 10, 11}, {12, 13, 14, 15, 16}}));
    expectEqual({1, 2, 3}, solution.findDiagonalOrder({{1, 2, 3}}));
}
