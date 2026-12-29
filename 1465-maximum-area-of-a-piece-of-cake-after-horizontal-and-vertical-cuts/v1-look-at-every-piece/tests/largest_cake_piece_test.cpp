#include "../src/largest_cake_piece.hpp"

#include "check.hpp"

static LargestCakePiece solution;

TEST(examples) {
    expectEqual(4, solution.maxArea(5, 4, {1, 2, 4}, {1, 3}));
    expectEqual(6, solution.maxArea(5, 4, {3, 1}, {1}));
    expectEqual(9, solution.maxArea(5, 4, {3}, {3}));
    expectEqual(81, solution.maxArea(1000000000, 1000000000, {2}, {2}));
}
