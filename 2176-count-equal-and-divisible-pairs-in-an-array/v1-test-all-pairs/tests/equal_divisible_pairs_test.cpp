#include "../src/equal_divisible_pairs.hpp"

#include "check.hpp"

static EqualDivisiblePairs solution;

TEST(examples) {
    expectEqual(4, solution.countPairs({3, 1, 2, 2, 2, 1, 3}, 2));
    expectEqual(0, solution.countPairs({1, 2, 3, 4}, 1));
    expectEqual(6, solution.countPairs({5, 5, 5, 5}, 1));
    expectEqual(15, solution.countPairs({7, 7, 7, 7, 7, 7, 7, 7}, 6));
}
