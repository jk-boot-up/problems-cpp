#include "../src/number_of_digit_one.hpp"

#include "check.hpp"

static NumberOfDigitOne solution;

TEST(examples) {
    expectEqual(6, solution.countDigitOne(13));
    expectEqual(0, solution.countDigitOne(0));
    expectEqual(1, solution.countDigitOne(1));
    expectEqual(301, solution.countDigitOne(1000));
    expectEqual(600001, solution.countDigitOne(1000000));
}
