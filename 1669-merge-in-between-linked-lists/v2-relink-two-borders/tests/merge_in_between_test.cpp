#include "../src/merge_in_between.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static MergeInBetween solution;

TEST(examples) {
    expectEqual({10, 1, 13, 1000000, 1000001, 1000002, 5},
                ListNode::toArray(solution.mergeInBetween(ListNode::of({10, 1, 13, 6, 9, 5}), 3, 4,
                                                          ListNode::of({1000000, 1000001, 1000002}))));
    expectEqual({0, 1, 70, 71, 72, 6}, ListNode::toArray(solution.mergeInBetween(ListNode::of({0, 1, 2, 3, 4, 5, 6}), 2,
                                                                                 5, ListNode::of({70, 71, 72}))));
    expectEqual({1, 9, 3},
                ListNode::toArray(solution.mergeInBetween(ListNode::of({1, 2, 3}), 1, 1, ListNode::of({9}))));
}
