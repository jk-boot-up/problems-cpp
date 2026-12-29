#include "../src/four_divisors.hpp"

#include "check.hpp"

static FourDivisors solution;

TEST(examples) {
    expectEqual(32, solution.sumFourDivisors({21, 4, 7}));
    expectEqual(64, solution.sumFourDivisors({21, 21}));
    expectEqual(0, solution.sumFourDivisors({1, 2, 3, 4, 5}));
    expectEqual(33, solution.sumFourDivisors({8, 10, 16}));
}
