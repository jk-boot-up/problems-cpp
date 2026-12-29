#include "../src/matchstick_square.hpp"

#include "check.hpp"

static MatchstickSquare solution;

TEST(examples) {
    expectTrue(solution.makesquare({1, 1, 2, 2, 2}));
    expectFalse(solution.makesquare({3, 3, 3, 3, 4}));
    expectFalse(solution.makesquare({1, 2, 3}));
    expectTrue(solution.makesquare({5, 5, 5, 5, 4, 4, 4, 4, 3, 3, 3, 3}));
}
