#include "../src/max_k_sum_pairs.hpp"

#include "check.hpp"

static MaxKSumPairs solution;

TEST(examples) {
    expectEqual(2, solution.maxOperations({1, 2, 3, 4}, 5));
    expectEqual(1, solution.maxOperations({3, 1, 3, 4, 3}, 6));
}
