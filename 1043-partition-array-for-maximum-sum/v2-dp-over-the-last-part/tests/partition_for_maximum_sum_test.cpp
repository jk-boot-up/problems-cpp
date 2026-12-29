#include "../src/partition_for_maximum_sum.hpp"

#include "check.hpp"

static PartitionForMaximumSum solution;

TEST(examples) {
    expectEqual(84, solution.maxSumAfterPartitioning({1, 15, 7, 9, 2, 5, 10}, 3));
    expectEqual(83, solution.maxSumAfterPartitioning({1, 4, 1, 5, 7, 3, 6, 1, 9, 9, 3}, 4));
    expectEqual(1, solution.maxSumAfterPartitioning({1}, 1));
}
