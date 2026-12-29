#include "../src/arithmetic_progression.hpp"

#include "check.hpp"

static ArithmeticProgression solution;

TEST(examples) {
    expectTrue(solution.canMakeArithmeticProgression({3, 5, 1}));
    expectFalse(solution.canMakeArithmeticProgression({1, 2, 4}));
    expectTrue(solution.canMakeArithmeticProgression({7, 7, 7}));
    expectFalse(solution.canMakeArithmeticProgression({1, 3, 3, 7}));
    expectTrue(solution.canMakeArithmeticProgression({20, -10, 0, 10, -20}));
}
