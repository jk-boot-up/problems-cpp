#include "../src/rotated_digits.hpp"

#include "check.hpp"

static RotatedDigits solution;

TEST(examples) {
    expectEqual(4, solution.rotatedDigits(10));
    expectEqual(0, solution.rotatedDigits(1));
    expectEqual(1, solution.rotatedDigits(2));
    expectEqual(40, solution.rotatedDigits(100));
    expectEqual(247, solution.rotatedDigits(857));
}
