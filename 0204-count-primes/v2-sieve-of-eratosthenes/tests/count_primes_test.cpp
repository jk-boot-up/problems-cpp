#include "../src/count_primes.hpp"

#include "check.hpp"

static CountPrimes solution;

static void counts(int n, int expected) { expectEqual(expected, solution.countPrimes(n)); }

TEST(countsTable) {
    counts(0, 0);
    counts(1, 0);
    counts(2, 0);
    counts(3, 1);
    counts(10, 4);
    counts(11, 4);
    counts(12, 5);
    counts(100, 25);
    counts(10000, 1229);
}
