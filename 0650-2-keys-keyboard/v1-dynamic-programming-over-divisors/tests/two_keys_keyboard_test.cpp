#include "../src/two_keys_keyboard.hpp"

#include "check.hpp"

static TwoKeysKeyboard solution;

static void steps(int n, int expected) { expectEqual(expected, solution.minSteps(n)); }

TEST(stepsTable) {
    steps(1, 0);
    steps(2, 2);
    steps(3, 3);
    steps(4, 4);
    steps(6, 5);
    steps(9, 6);
    steps(997, 997);
    steps(1000, 21);
}
