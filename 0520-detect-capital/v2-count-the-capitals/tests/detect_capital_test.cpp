#include "../src/detect_capital.hpp"

#include "check.hpp"

static DetectCapital solution;

TEST(examples) {
    expectTrue(solution.detectCapitalUse("USA"));
    expectFalse(solution.detectCapitalUse("FlaG"));
    expectTrue(solution.detectCapitalUse("leetcode"));
    expectTrue(solution.detectCapitalUse("Google"));
    expectFalse(solution.detectCapitalUse("mL"));
}
