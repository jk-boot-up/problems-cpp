#include "../src/stone_game_nine.hpp"

#include "check.hpp"

static StoneGameNine solution;

TEST(examples) {
    expectTrue(solution.stoneGameIX({2, 1}));
    expectFalse(solution.stoneGameIX({2}));
    expectFalse(solution.stoneGameIX({5, 1, 2, 4, 3}));
    expectTrue(solution.stoneGameIX({1, 1, 1, 3}));
    expectFalse(solution.stoneGameIX({1, 1, 3}));
}
