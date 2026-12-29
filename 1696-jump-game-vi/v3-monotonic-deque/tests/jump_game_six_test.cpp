#include "../src/jump_game_six.hpp"

#include "check.hpp"

static JumpGameSix solution;

TEST(examples) {
    expectEqual(7, solution.maxResult({1, -1, -2, 4, -7, 3}, 2));
    expectEqual(17, solution.maxResult({10, -5, -2, 4, 0, 3}, 3));
    expectEqual(0, solution.maxResult({1, -5, -20, 4, -1, 3, -6, -3}, 2));
    expectEqual(-5, solution.maxResult({-5}, 9));
}
