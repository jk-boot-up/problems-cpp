#include "../src/divisible_digit_product.hpp"

#include "check.hpp"

static DivisibleDigitProduct solution;

TEST(examples) {
    expectEqual(10, solution.smallestNumber(10, 2));
    expectEqual(16, solution.smallestNumber(15, 3));
    expectEqual(20, solution.smallestNumber(11, 10));
    expectEqual(100, solution.smallestNumber(100, 7));
    expectEqual(7, solution.smallestNumber(1, 7));
}
