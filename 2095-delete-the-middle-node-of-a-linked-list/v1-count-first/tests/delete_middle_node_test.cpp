#include "../src/delete_middle_node.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static DeleteMiddleNode solution;

TEST(examples) {
    expectEqual({1, 3, 4, 1, 2, 6}, ListNode::toArray(solution.deleteMiddle(ListNode::of({1, 3, 4, 7, 1, 2, 6}))));
    expectEqual({1, 2, 4}, ListNode::toArray(solution.deleteMiddle(ListNode::of({1, 2, 3, 4}))));
    expectEqual({2}, ListNode::toArray(solution.deleteMiddle(ListNode::of({2, 1}))));
    expectTrue(solution.deleteMiddle(ListNode::of({1})) == nullptr);
}
