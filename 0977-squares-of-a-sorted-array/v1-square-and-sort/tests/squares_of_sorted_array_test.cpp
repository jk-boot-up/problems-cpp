#include "../src/squares_of_sorted_array.hpp"

#include "check.hpp"

static SquaresOfSortedArray solution;

TEST(examples) {
    expectEqual({0, 1, 9, 16, 100}, solution.sortedSquares({-4, -1, 0, 3, 10}));
    expectEqual({4, 9, 9, 49, 121}, solution.sortedSquares({-7, -3, 2, 3, 11}));
}
