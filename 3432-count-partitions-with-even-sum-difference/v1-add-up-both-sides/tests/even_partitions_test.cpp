#include "../src/even_partitions.hpp"

#include "check.hpp"

static EvenPartitions solution;

TEST(examples) {
    expectEqual(4, solution.countPartitions({10, 10, 3, 7, 6}));
    expectEqual(0, solution.countPartitions({1, 2, 2}));
    expectEqual(3, solution.countPartitions({2, 4, 6, 8}));
}
