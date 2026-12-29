#include "../src/consecutive_numbers_sum.hpp"

#include "check.hpp"

static ConsecutiveNumbersSum solution;

TEST(examples) {
    expectEqual(2, solution.consecutiveNumbersSum(5));
    expectEqual(3, solution.consecutiveNumbersSum(9));
    expectEqual(4, solution.consecutiveNumbersSum(15));
    expectEqual(1, solution.consecutiveNumbersSum(16));
    expectEqual(6, solution.consecutiveNumbersSum(90));
}
