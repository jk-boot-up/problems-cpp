#include "../src/divisor_game.hpp"

#include "check.hpp"

static DivisorGame solution;

TEST(examples) {
    expectTrue(solution.divisorGame(2));
    expectFalse(solution.divisorGame(3));
    expectFalse(solution.divisorGame(1));
    expectTrue(solution.divisorGame(1000));
    expectFalse(solution.divisorGame(999));
}
