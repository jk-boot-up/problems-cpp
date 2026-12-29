#include "../src/swap_nodes_in_list.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static SwapNodesInList solution;

TEST(examples) {
    expectEqual({1, 4, 3, 2, 5}, ListNode::toArray(solution.swapNodes(ListNode::of({1, 2, 3, 4, 5}), 2)));
    expectEqual({7, 9, 6, 6, 8, 7, 3, 0, 9, 5},
                ListNode::toArray(solution.swapNodes(ListNode::of({7, 9, 6, 6, 7, 8, 3, 0, 9, 5}), 5)));
    expectEqual({1}, ListNode::toArray(solution.swapNodes(ListNode::of({1}), 1)));
    expectEqual({2, 1}, ListNode::toArray(solution.swapNodes(ListNode::of({1, 2}), 1)));
    expectEqual({1, 2, 3}, ListNode::toArray(solution.swapNodes(ListNode::of({1, 2, 3}), 2)));
}
