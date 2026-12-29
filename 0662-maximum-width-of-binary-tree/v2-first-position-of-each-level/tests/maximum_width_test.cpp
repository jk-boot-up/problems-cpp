#include "../src/maximum_width.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static MaximumWidth solution;

TEST(examples) {
    expectEqual(4, solution.widthOfBinaryTree(TreeNode::of({1, 3, 2, 5, 3, null, 9})));
    expectEqual(7, solution.widthOfBinaryTree(TreeNode::of({1, 3, 2, 5, null, null, 9, 6, null, 7})));
    expectEqual(2, solution.widthOfBinaryTree(TreeNode::of({1, 3, 2, 5})));
}
