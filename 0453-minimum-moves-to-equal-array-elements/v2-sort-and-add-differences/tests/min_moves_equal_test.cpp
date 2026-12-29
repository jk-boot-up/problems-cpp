#include "../src/min_moves_equal.hpp"

#include "check.hpp"

static MinMovesEqual solution;

TEST(examples) {
    expectEqual(3, solution.minMoves({1, 2, 3}));
    expectEqual(0, solution.minMoves({1, 1, 1}));
    expectEqual(5, solution.minMoves({-2, 3}));
    expectEqual(7, solution.minMoves({1, 2, 5, 3}));
}
