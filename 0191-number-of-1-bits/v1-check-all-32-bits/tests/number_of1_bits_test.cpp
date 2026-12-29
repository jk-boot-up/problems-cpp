#include "../src/number_of1_bits.hpp"

#include "check.hpp"

static NumberOf1Bits solution;

static void counts(int n, int expected) { expectEqual(expected, solution.hammingWeight(n)); }

TEST(countsTable) {
    counts(11, 3);
    counts(128, 1);
    counts(2147483645, 30);
    counts(1, 1);
}
