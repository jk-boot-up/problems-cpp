#include "../src/deci_binary_partition.hpp"

#include "check.hpp"

static DeciBinaryPartition solution;

TEST(examples) {
    expectEqual(3, solution.minPartitions("32"));
    expectEqual(8, solution.minPartitions("82734"));
    expectEqual(9, solution.minPartitions("27346209830709182346"));
}
