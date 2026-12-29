#include "../src/reverse_linked_list.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static ReverseLinkedList solution;

TEST(five) { expectEqual({5, 4, 3, 2, 1}, ListNode::toArray(solution.reverseList(ListNode::of({1, 2, 3, 4, 5})))); }

TEST(emptyAndSingle) {
    expectTrue(solution.reverseList(nullptr) == nullptr);
    expectEqual({1}, ListNode::toArray(solution.reverseList(ListNode::of({1}))));
}
