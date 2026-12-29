#include "../src/consecutive_ones.hpp"

#include "check.hpp"

static ConsecutiveOnes solution;

TEST(examples) {
    expectEqual(1, solution.minMoves({1, 0, 0, 1, 0, 1}, 2));
    expectEqual(5, solution.minMoves({1, 0, 0, 0, 0, 0, 1, 1}, 3));
    expectEqual(0, solution.minMoves({1, 1, 0, 1}, 2));
    expectEqual(0, solution.minMoves({0, 1}, 1));
    expectEqual(4, solution.minMoves({1, 0, 1, 0, 1, 0, 1}, 4));
}
