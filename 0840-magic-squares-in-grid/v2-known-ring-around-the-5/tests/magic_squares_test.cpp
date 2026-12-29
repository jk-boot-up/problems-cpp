#include "../src/magic_squares.hpp"

#include "check.hpp"

static MagicSquares solution;

TEST(examples) {
    expectEqual(1, solution.numMagicSquaresInside({{4, 3, 8, 4}, {9, 5, 1, 9}, {2, 7, 6, 2}}));
    expectEqual(0, solution.numMagicSquaresInside({{8}}));
    expectEqual(0, solution.numMagicSquaresInside({{5, 5, 5}, {5, 5, 5}, {5, 5, 5}}));
    expectEqual(1, solution.numMagicSquaresInside({{8, 1, 6}, {3, 5, 7}, {4, 9, 2}}));
    expectEqual(0, solution.numMagicSquaresInside({{1, 8, 3}, {6, 5, 4}, {7, 2, 9}}));
}
