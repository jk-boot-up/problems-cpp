#include "../src/sum_of_square_numbers.hpp"

#include "check.hpp"

static SumOfSquareNumbers solution;

TEST(examples) {
    expectTrue(solution.judgeSquareSum(5));
    expectFalse(solution.judgeSquareSum(3));
    expectTrue(solution.judgeSquareSum(0));
    expectTrue(solution.judgeSquareSum(4));
    expectTrue(solution.judgeSquareSum(2147483600));
    expectFalse(solution.judgeSquareSum(2147483647));
}
