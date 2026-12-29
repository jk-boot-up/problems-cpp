#include "../src/diagonal_traverse.hpp"

#include "check.hpp"

static DiagonalTraverse solution;

TEST(examples) {
    expectEqual({1, 2, 4, 7, 5, 3, 6, 8, 9}, solution.findDiagonalOrder({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
    expectEqual({1, 2, 3, 4}, solution.findDiagonalOrder({{1, 2}, {3, 4}}));
    expectEqual({1, 2, 3}, solution.findDiagonalOrder({{1, 2, 3}}));
    expectEqual({1, 2, 3}, solution.findDiagonalOrder({{1}, {2}, {3}}));
}
