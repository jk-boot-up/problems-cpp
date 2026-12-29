#include "../src/sum_of_two_integers.hpp"

#include "check.hpp"

static SumOfTwoIntegers solution;

static void sums(int a, int b, int expected) { expectEqual(expected, solution.getSum(a, b)); }

TEST(sumsTable) {
    sums(1, 2, 3);
    sums(2, 3, 5);
    sums(-1, 1, 0);
    sums(-12, -8, -20);
    sums(1000, -999, 1);
}
