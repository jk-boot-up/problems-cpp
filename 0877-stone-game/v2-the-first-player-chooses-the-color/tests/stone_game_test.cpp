#include "../src/stone_game.hpp"

#include "check.hpp"

static StoneGame solution;

TEST(examples) {
    expectTrue(solution.stoneGame({5, 3, 4, 5}));
    expectTrue(solution.stoneGame({3, 7, 2, 3}));
    expectTrue(solution.stoneGame({1, 2}));
}
