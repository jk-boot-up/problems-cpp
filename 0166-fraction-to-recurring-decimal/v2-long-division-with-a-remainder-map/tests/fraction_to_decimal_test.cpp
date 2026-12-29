#include "../src/fraction_to_decimal.hpp"

#include <climits>

#include "check.hpp"

static FractionToDecimal solution;

TEST(examples) {
    expectEqual("0.5", solution.fractionToDecimal(1, 2));
    expectEqual("2", solution.fractionToDecimal(2, 1));
    expectEqual("0.(012)", solution.fractionToDecimal(4, 333));
    expectEqual("0.1(6)", solution.fractionToDecimal(1, 6));
    expectEqual("-6.25", solution.fractionToDecimal(-50, 8));
    expectEqual("0", solution.fractionToDecimal(0, -5));
}

TEST(extremes) {
    expectEqual("0.0000000004656612873077392578125", solution.fractionToDecimal(-1, INT_MIN));
    expectEqual("2147483648", solution.fractionToDecimal(INT_MIN, -1));
}
