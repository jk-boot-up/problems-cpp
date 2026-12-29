#include "../src/can_i_win.hpp"

#include "check.hpp"

static CanIWin solution;

TEST(examples) {
    expectFalse(solution.canIWin(10, 11));
    expectTrue(solution.canIWin(10, 0));
    expectTrue(solution.canIWin(10, 1));
    expectFalse(solution.canIWin(4, 11));
    expectTrue(solution.canIWin(4, 6));
    expectFalse(solution.canIWin(5, 16));
}
