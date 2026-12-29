#include "../src/partition_list.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static PartitionList solution;

TEST(example1) {
    expectEqual({1, 2, 2, 4, 3, 5}, ListNode::toArray(solution.partition(ListNode::of({1, 4, 3, 2, 5, 2}), 3)));
}

TEST(twoNodes) { expectEqual({1, 2}, ListNode::toArray(solution.partition(ListNode::of({2, 1}), 2))); }

TEST(empty) { expectTrue(solution.partition(nullptr, 0) == nullptr); }
