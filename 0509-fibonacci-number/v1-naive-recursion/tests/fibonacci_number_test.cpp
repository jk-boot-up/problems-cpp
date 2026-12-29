#include "../src/fibonacci_number.hpp"

#include "check.hpp"

static FibonacciNumber solution;

static void values(int n, int expected) { expectEqual(expected, solution.fib(n)); }

TEST(valuesTable) {
    values(0, 0);
    values(1, 1);
    values(2, 1);
    values(3, 2);
    values(4, 3);
    values(30, 832040);
}
