#include "../src/elimination_game.hpp"

#include "check.hpp"

static EliminationGame solution;

TEST(examples) {
    expectEqual(6, solution.lastRemaining(9));
    expectEqual(1, solution.lastRemaining(1));
    expectEqual(8, solution.lastRemaining(10));
    expectEqual(54, solution.lastRemaining(100));
}
