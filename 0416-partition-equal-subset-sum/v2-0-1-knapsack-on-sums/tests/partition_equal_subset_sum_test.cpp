#include "../src/partition_equal_subset_sum.hpp"

#include "check.hpp"

static PartitionEqualSubsetSum solution;

TEST(examples) {
    expectTrue(solution.canPartition({1, 5, 11, 5}));
    expectFalse(solution.canPartition({1, 2, 3, 5}));
    expectFalse(solution.canPartition({1}));
}
