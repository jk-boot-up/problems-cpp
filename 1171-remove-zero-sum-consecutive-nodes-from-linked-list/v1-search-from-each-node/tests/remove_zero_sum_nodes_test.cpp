#include "../src/remove_zero_sum_nodes.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static RemoveZeroSumNodes solution;

TEST(examples) {
    expectEqual({3, 1}, ListNode::toArray(solution.removeZeroSumSublists(ListNode::of({1, 2, -3, 3, 1}))));
    expectEqual({1, 2, 4}, ListNode::toArray(solution.removeZeroSumSublists(ListNode::of({1, 2, 3, -3, 4}))));
    expectEqual({1}, ListNode::toArray(solution.removeZeroSumSublists(ListNode::of({1, 2, 3, -3, -2}))));
    expectTrue(solution.removeZeroSumSublists(ListNode::of({1, -1})) == nullptr);
}
