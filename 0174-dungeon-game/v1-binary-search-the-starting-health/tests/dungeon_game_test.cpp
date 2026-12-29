#include "../src/dungeon_game.hpp"

#include "check.hpp"

static DungeonGame solution;

TEST(examples) {
    expectEqual(7, solution.calculateMinimumHP({{-2, -3, 3}, {-5, -10, 1}, {10, 30, -5}}));
    expectEqual(1, solution.calculateMinimumHP({{0}}));
    expectEqual(1, solution.calculateMinimumHP({{100}}));
    expectEqual(4, solution.calculateMinimumHP({{-1, -2}}));
}
