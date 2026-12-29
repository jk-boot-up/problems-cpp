#include "../src/dice_rolls_target_sum.hpp"

#include "check.hpp"

static DiceRollsTargetSum solution;

static void ways(int n, int k, int target, int expected) {
    expectEqual(expected, solution.numRollsToTarget(n, k, target));
}

TEST(waysTable) {
    ways(1, 6, 3, 1);
    ways(2, 6, 7, 6);
    ways(30, 30, 500, 222616187);
    ways(2, 6, 13, 0);
    ways(3, 2, 4, 3);
}
