#include "../src/twenty_one_game.hpp"

#include "check.hpp"

static TwentyOneGame solution;

TEST(examples) {
    expectNear(1.0, solution.new21Game(10, 1, 10), 1e-5);
    expectNear(0.6, solution.new21Game(6, 1, 10), 1e-5);
    expectNear(0.73278, solution.new21Game(21, 17, 10), 1e-5);
    expectNear(1.0, solution.new21Game(0, 0, 1), 1e-5);
}
