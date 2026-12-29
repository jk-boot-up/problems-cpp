#include "../src/second_largest_digit.hpp"

#include "check.hpp"

static SecondLargestDigit solution;

TEST(examples) {
    expectEqual(2, solution.secondHighest("dfa12321afd"));
    expectEqual(-1, solution.secondHighest("abc1111"));
    expectEqual(-1, solution.secondHighest("xyz"));
    expectEqual(8, solution.secondHighest("8a9"));
    expectEqual(0, solution.secondHighest("ck077"));
}
