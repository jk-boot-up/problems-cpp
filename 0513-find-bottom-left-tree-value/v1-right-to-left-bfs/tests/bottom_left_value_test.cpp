#include "../src/bottom_left_value.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static BottomLeftValue solution;

TEST(examples) {
    expectEqual(1, solution.findBottomLeftValue(TreeNode::of({2, 1, 3})));
    expectEqual(7, solution.findBottomLeftValue(TreeNode::of({1, 2, 3, 4, null, 5, 6, null, null, 7})));
    expectEqual(5, solution.findBottomLeftValue(TreeNode::of({5})));
    expectEqual(3, solution.findBottomLeftValue(TreeNode::of({1, null, 2, null, 3})));
}
