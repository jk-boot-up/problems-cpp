#include "../src/partition_k_subsets.hpp"

#include "check.hpp"

static PartitionKSubsets solution;

TEST(examples) {
    expectTrue(solution.canPartitionKSubsets({4, 3, 2, 3, 5, 2, 1}, 4));
    expectFalse(solution.canPartitionKSubsets({1, 2, 3, 4}, 3));
    expectTrue(solution.canPartitionKSubsets({2, 2, 2, 2}, 2));
    expectFalse(solution.canPartitionKSubsets({1, 1, 1, 6}, 3));
    expectTrue(solution.canPartitionKSubsets({5}, 1));
}
