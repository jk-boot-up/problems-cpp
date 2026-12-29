#include "../src/circular_game_winner.hpp"

#include "check.hpp"

static CircularGameWinner solution;

TEST(examples) {
    expectEqual(3, solution.findTheWinner(5, 2));
    expectEqual(1, solution.findTheWinner(6, 5));
    expectEqual(1, solution.findTheWinner(1, 1));
    expectEqual(7, solution.findTheWinner(7, 1));
}
