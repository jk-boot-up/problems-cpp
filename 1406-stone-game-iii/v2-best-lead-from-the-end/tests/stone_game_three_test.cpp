#include "../src/stone_game_three.hpp"

#include "check.hpp"

static StoneGameThree solution;

TEST(examples) {
    expectEqual("Bob", solution.stoneGameIII({1, 2, 3, 7}));
    expectEqual("Alice", solution.stoneGameIII({1, 2, 3, -9}));
    expectEqual("Tie", solution.stoneGameIII({1, 2, 3, 6}));
    expectEqual("Alice", solution.stoneGameIII({1, 2, 3, -1, -2, -3, 7}));
}
