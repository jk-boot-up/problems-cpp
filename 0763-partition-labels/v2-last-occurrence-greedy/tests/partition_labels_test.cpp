#include "../src/partition_labels.hpp"

#include "check.hpp"

static PartitionLabels solution;

TEST(examples) {
    expectEqual({9, 7, 8}, solution.partitionLabels("ababcbacadefegdehijhklij"));
    expectEqual({10}, solution.partitionLabels("eccbbbbdec"));
    expectEqual({1, 1, 1}, solution.partitionLabels("abc"));
}
