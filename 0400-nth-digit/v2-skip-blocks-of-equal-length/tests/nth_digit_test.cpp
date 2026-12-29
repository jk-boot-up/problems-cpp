#include "../src/nth_digit.hpp"

#include "check.hpp"

static NthDigit solution;

TEST(examples) {
    expectEqual(3, solution.findNthDigit(3));
    expectEqual(0, solution.findNthDigit(11));
    expectEqual(9, solution.findNthDigit(9));
    expectEqual(1, solution.findNthDigit(1000000));
    expectEqual(2, solution.findNthDigit(2147483647));
}
