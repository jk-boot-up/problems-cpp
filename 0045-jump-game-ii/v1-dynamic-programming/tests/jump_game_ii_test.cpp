#include "../src/jump_game_ii.hpp"

#include "check.hpp"

static JumpGameII solution;

TEST(example1) { expectEqual(2, solution.jump({2, 3, 1, 1, 4})); }

TEST(example2) { expectEqual(2, solution.jump({2, 3, 0, 1, 4})); }

TEST(alreadyThere) { expectEqual(0, solution.jump({0})); }

TEST(oneStepEachTime) { expectEqual(3, solution.jump({1, 1, 1, 1})); }
