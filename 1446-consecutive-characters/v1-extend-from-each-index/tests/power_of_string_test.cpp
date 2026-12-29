#include "../src/power_of_string.hpp"

#include "check.hpp"

static PowerOfString solution;

TEST(examples) {
    expectEqual(2, solution.maxPower("leetcode"));
    expectEqual(5, solution.maxPower("abbcccddddeeeeedcba"));
    expectEqual(1, solution.maxPower("j"));
}
