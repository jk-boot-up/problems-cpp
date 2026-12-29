#include "../src/integer_break.hpp"

#include "check.hpp"

static IntegerBreak solution;

static void products(int n, int expected) { expectEqual(expected, solution.integerBreak(n)); }

TEST(productsTable) {
    products(2, 1);
    products(3, 2);
    products(4, 4);
    products(5, 6);
    products(6, 9);
    products(7, 12);
    products(8, 18);
    products(10, 36);
    products(58, 1549681956);
}
