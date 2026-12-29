#include "../src/swap_nodes_in_pairs.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static SwapNodesInPairs solution;

TEST(examples) {
    expectEqual({2, 1, 4, 3}, ListNode::toArray(solution.swapPairs(ListNode::of({1, 2, 3, 4}))));
    expectEqual({2, 1, 3}, ListNode::toArray(solution.swapPairs(ListNode::of({1, 2, 3}))));
    expectTrue(solution.swapPairs(nullptr) == nullptr);
}
