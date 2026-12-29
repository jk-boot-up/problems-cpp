#include "../src/middle_of_linked_list.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static MiddleOfLinkedList solution;

TEST(examples) {
    expectEqual({3, 4, 5}, ListNode::toArray(solution.middleNode(ListNode::of({1, 2, 3, 4, 5}))));
    expectEqual({4, 5, 6}, ListNode::toArray(solution.middleNode(ListNode::of({1, 2, 3, 4, 5, 6}))));
}
