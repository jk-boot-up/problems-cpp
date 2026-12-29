#include "../src/array_partition.hpp"

#include "check.hpp"

static ArrayPartition solution;

TEST(examples) {
    expectEqual(4, solution.arrayPairSum({1, 4, 3, 2}));
    expectEqual(9, solution.arrayPairSum({6, 2, 6, 5, 1, 2}));
}
