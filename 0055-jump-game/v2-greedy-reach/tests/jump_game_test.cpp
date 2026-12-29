#include "../src/jump_game.hpp"

#include "check.hpp"

static JumpGame solution;

TEST(reachable) { expectTrue(solution.canJump({2, 3, 1, 1, 4})); }

TEST(blockedByZero) { expectFalse(solution.canJump({3, 2, 1, 0, 4})); }

TEST(singleElement) { expectTrue(solution.canJump({0})); }
