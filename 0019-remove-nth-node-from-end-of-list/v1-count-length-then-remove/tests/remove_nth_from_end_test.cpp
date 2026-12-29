#include "../src/remove_nth_from_end.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static RemoveNthFromEnd solution;

TEST(middle) {
    expectEqual({1, 2, 3, 5}, ListNode::toArray(solution.removeNthFromEnd(ListNode::of({1, 2, 3, 4, 5}), 2)));
}

TEST(onlyNode) { expectTrue(solution.removeNthFromEnd(ListNode::of({1}), 1) == nullptr); }

TEST(head) { expectEqual({2}, ListNode::toArray(solution.removeNthFromEnd(ListNode::of({1, 2}), 2))); }
