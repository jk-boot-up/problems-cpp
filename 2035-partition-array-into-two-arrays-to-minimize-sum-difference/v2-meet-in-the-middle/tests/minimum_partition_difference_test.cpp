#include "../src/minimum_partition_difference.hpp"

#include "check.hpp"

static MinimumPartitionDifference solution;

TEST(examples) {
    expectEqual(2, solution.minimumDifference({3, 9, 7, 3}));
    expectEqual(72, solution.minimumDifference({-36, 36}));
    expectEqual(0, solution.minimumDifference({2, -1, 0, 4, -2, -9}));
    expectEqual(1, solution.minimumDifference({1, 2, 3, 4, 5, 6, 7, 8, 9, 10}));
}
