#include "../src/count_fair_pairs.hpp"

#include "check.hpp"

static CountFairPairs solution;

TEST(examples) {
    expectEqual(6LL, solution.countFairPairs({0, 1, 7, 4, 4, 5}, 3, 6));
    expectEqual(1LL, solution.countFairPairs({1, 7, 9, 2, 5}, 11, 11));
    expectEqual(0LL, solution.countFairPairs({3}, 0, 10));
    expectEqual(3LL, solution.countFairPairs({-1, -1, -1}, -2, -2));
}
