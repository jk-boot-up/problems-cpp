#include "../src/next_larger_nodes.hpp"

#include "../src/list_node.hpp"
#include "check.hpp"

static NextLargerNodes solution;

TEST(examples) {
    expectEqual({5, 5, 0}, solution.nextLargerNodes(ListNode::of({2, 1, 5})));
    expectEqual({7, 0, 5, 5, 0}, solution.nextLargerNodes(ListNode::of({2, 7, 4, 3, 5})));
    expectEqual({0, 0}, solution.nextLargerNodes(ListNode::of({3, 3})));
}
