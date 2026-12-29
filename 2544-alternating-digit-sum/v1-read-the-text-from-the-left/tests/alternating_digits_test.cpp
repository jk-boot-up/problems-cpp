#include "../src/alternating_digits.hpp"

#include "check.hpp"

static AlternatingDigits solution;

TEST(examples) {
    expectEqual(4, solution.alternateDigitSum(521));
    expectEqual(1, solution.alternateDigitSum(111));
    expectEqual(0, solution.alternateDigitSum(886996));
}
