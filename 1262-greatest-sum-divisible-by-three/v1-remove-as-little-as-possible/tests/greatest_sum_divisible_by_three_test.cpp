#include "../src/greatest_sum_divisible_by_three.hpp"

#include "check.hpp"

static GreatestSumDivisibleByThree solution;

TEST(examples) {
    expectEqual(18, solution.maxSumDivThree({3, 6, 5, 1, 8}));
    expectEqual(0, solution.maxSumDivThree({4}));
    expectEqual(12, solution.maxSumDivThree({1, 2, 3, 4, 4}));
    expectEqual(15, solution.maxSumDivThree({2, 6, 2, 2, 7}));
}
