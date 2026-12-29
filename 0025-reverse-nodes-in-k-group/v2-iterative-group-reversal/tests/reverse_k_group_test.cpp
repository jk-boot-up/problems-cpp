#include "../src/reverse_k_group.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static ReverseKGroup solution;

TEST(pairs) {
    expectEqual({2, 1, 4, 3, 5}, ListNode::toArray(solution.reverseKGroup(ListNode::of({1, 2, 3, 4, 5}), 2)));
}

TEST(triples) {
    expectEqual({3, 2, 1, 4, 5}, ListNode::toArray(solution.reverseKGroup(ListNode::of({1, 2, 3, 4, 5}), 3)));
}

TEST(kOne) { expectEqual({1, 2}, ListNode::toArray(solution.reverseKGroup(ListNode::of({1, 2}), 1))); }
