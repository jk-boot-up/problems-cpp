#include "../src/min_steps_anagram.hpp"

#include "check.hpp"

static MinStepsAnagram solution;

TEST(examples) {
    expectEqual(1, solution.minSteps("bab", "aba"));
    expectEqual(5, solution.minSteps("leetcode", "practice"));
    expectEqual(0, solution.minSteps("anagram", "mangaar"));
    expectEqual(2, solution.minSteps("aa", "bb"));
}
