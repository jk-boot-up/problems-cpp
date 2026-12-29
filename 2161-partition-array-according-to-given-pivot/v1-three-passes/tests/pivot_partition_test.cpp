#include "../src/pivot_partition.hpp"

#include "check.hpp"

static PivotPartition solution;

TEST(examples) {
    expectEqual({9, 5, 3, 10, 10, 12, 14}, solution.pivotArray({9, 12, 5, 10, 14, 3, 10}, 10));
    expectEqual({-3, 2, 4, 3}, solution.pivotArray({-3, 4, 3, 2}, 2));
    expectEqual({7}, solution.pivotArray({7}, 7));
}
