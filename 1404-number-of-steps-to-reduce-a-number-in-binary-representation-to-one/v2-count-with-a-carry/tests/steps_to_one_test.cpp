#include "../src/steps_to_one.hpp"

#include "check.hpp"

static StepsToOne solution;

TEST(examples) {
    expectEqual(6, solution.numSteps("1101"));
    expectEqual(1, solution.numSteps("10"));
    expectEqual(0, solution.numSteps("1"));
    expectEqual(9, solution.numSteps("11111111"));
}
