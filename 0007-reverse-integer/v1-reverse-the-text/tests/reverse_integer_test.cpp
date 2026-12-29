#include "../src/reverse_integer.hpp"

#include <climits>

#include "check.hpp"

static ReverseInteger solution;

static void reverses(int x, int expected) { expectEqual(expected, solution.reverse(x)); }

TEST(reversesTable) {
    reverses(123, 321);
    reverses(-123, -321);
    reverses(120, 21);
    reverses(0, 0);
    reverses(1534236469, 0);
    reverses(INT_MIN, 0);
    reverses(1463847412, 2147483641);
}
