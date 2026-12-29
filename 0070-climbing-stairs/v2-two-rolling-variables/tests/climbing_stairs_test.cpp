#include "../src/climbing_stairs.hpp"

#include "check.hpp"

static ClimbingStairs solution;

static void counts(int n, int expected) { expectEqual(expected, solution.climbStairs(n)); }

TEST(countsTable) {
    counts(1, 1);
    counts(2, 2);
    counts(3, 3);
    counts(5, 8);
    counts(45, 1836311903);
}
