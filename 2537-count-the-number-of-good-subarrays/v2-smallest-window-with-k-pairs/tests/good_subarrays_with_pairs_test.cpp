#include "../src/good_subarrays_with_pairs.hpp"

#include "check.hpp"

static GoodSubarraysWithPairs solution;

TEST(examples) {
    expectEqual(1LL, solution.countGood({1, 1, 1, 1, 1}, 10));
    expectEqual(4LL, solution.countGood({3, 1, 4, 3, 2, 2, 4}, 2));
    expectEqual(0LL, solution.countGood({1, 2, 3}, 1));
    expectEqual(3LL, solution.countGood({1, 1, 1}, 1));
}
