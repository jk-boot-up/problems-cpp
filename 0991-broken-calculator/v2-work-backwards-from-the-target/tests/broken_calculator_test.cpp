#include "../src/broken_calculator.hpp"

#include "check.hpp"

static BrokenCalculator solution;

TEST(examples) {
    expectEqual(2, solution.brokenCalc(2, 3));
    expectEqual(2, solution.brokenCalc(5, 8));
    expectEqual(3, solution.brokenCalc(3, 10));
    expectEqual(7, solution.brokenCalc(10, 3));
}
