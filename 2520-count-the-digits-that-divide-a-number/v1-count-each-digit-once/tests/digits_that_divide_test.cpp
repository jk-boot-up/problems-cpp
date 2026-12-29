#include "../src/digits_that_divide.hpp"

#include "check.hpp"

static DigitsThatDivide solution;

TEST(examples) {
    expectEqual(1, solution.countDigits(7));
    expectEqual(2, solution.countDigits(121));
    expectEqual(4, solution.countDigits(1248));
    expectEqual(0, solution.countDigits(757));
}
