#include "../src/reverse_linked_list_ii.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static ReverseLinkedListII solution;

TEST(middle) {
    expectEqual({1, 4, 3, 2, 5}, ListNode::toArray(solution.reverseBetween(ListNode::of({1, 2, 3, 4, 5}), 2, 4)));
}

TEST(single) { expectEqual({5}, ListNode::toArray(solution.reverseBetween(ListNode::of({5}), 1, 1))); }

TEST(whole) { expectEqual({3, 2, 1}, ListNode::toArray(solution.reverseBetween(ListNode::of({1, 2, 3}), 1, 3))); }
