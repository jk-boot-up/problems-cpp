#include "../src/steps_to_zero.hpp"

#include "check.hpp"

static StepsToZero solution;

static void steps(int num, int expected) { expectEqual(expected, solution.numberOfSteps(num)); }

TEST(stepsTable) {
    steps(14, 6);
    steps(8, 4);
    steps(123, 12);
    steps(0, 0);
}
