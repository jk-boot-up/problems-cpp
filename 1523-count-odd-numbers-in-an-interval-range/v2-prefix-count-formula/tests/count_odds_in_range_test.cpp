#include "../src/count_odds_in_range.hpp"

#include "check.hpp"

static CountOddsInRange solution;

static void count(int low, int high, int expected) { expectEqual(expected, solution.countOdds(low, high)); }

TEST(countTable) {
    count(3, 7, 3);
    count(8, 10, 1);
    count(0, 0, 0);
    count(1, 1, 1);
    count(2, 2, 0);
    count(0, 1000000000, 500000000);
    count(999999999, 1000000000, 1);
}
