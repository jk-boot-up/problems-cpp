#include "../src/divide_two_integers.hpp"

#include <climits>

#include "check.hpp"

static DivideTwoIntegers solution;

static void divides(int a, int b, int expected) { expectEqual(expected, solution.divide(a, b)); }

TEST(dividesTable) {
    divides(10, 3, 3);
    divides(7, -3, -2);
    divides(INT_MIN, -1, 2147483647);
    divides(INT_MIN, 1, INT_MIN);
    divides(1, 1, 1);
    divides(0, 5, 0);
    divides(2147483647, 2, 1073741823);
}
