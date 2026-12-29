#include "../src/delete_node.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static DeleteNode solution;

TEST(examples) {
    ListNode* head = ListNode::of({4, 5, 1, 9});
    solution.deleteNode(head->next);
    expectEqual({4, 1, 9}, ListNode::toArray(head));
    ListNode* other = ListNode::of({4, 5, 1, 9});
    solution.deleteNode(other->next->next);
    expectEqual({4, 5, 9}, ListNode::toArray(other));
    ListNode* pair = ListNode::of({1, 2});
    solution.deleteNode(pair);
    expectEqual({2}, ListNode::toArray(pair));
}
