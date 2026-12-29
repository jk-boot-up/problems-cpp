#include "../src/arithmetic_slices.hpp"

#include "check.hpp"

static ArithmeticSlices solution;

TEST(examples) {
    expectEqual(3, solution.numberOfArithmeticSlices({1, 2, 3, 4}));
    expectEqual(0, solution.numberOfArithmeticSlices({1}));
    expectEqual(2, solution.numberOfArithmeticSlices({1, 2, 3, 8, 9, 10}));
    expectEqual(6, solution.numberOfArithmeticSlices({1, 3, 5, 7, 9}));
    expectEqual(1, solution.numberOfArithmeticSlices({7, 7, 7}));
}
