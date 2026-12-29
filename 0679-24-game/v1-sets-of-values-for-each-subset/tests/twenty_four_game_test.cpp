#include "../src/twenty_four_game.hpp"

#include "check.hpp"

static TwentyFourGame solution;

TEST(examples) {
    expectTrue(solution.judgePoint24({4, 1, 8, 7}));
    expectFalse(solution.judgePoint24({1, 2, 1, 2}));
    expectTrue(solution.judgePoint24({3, 3, 8, 8}));
    expectTrue(solution.judgePoint24({1, 3, 4, 6}));
    expectFalse(solution.judgePoint24({1, 1, 1, 1}));
}
