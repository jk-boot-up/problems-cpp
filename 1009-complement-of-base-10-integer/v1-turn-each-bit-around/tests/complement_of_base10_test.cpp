#include "../src/complement_of_base10.hpp"

#include "check.hpp"

static ComplementOfBase10 solution;

static void complements(int n, int expected) { expectEqual(expected, solution.bitwiseComplement(n)); }

TEST(complementsTable) {
    complements(5, 2);
    complements(7, 0);
    complements(10, 5);
    complements(0, 1);
    complements(1, 0);
}
