#include "../src/diameter_of_binary_tree.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static DiameterOfBinaryTree solution;

TEST(examples) {
    expectEqual(3, solution.diameterOfBinaryTree(TreeNode::of({1, 2, 3, 4, 5})));
    expectEqual(1, solution.diameterOfBinaryTree(TreeNode::of({1, 2})));
}

TEST(notThroughRoot) {
    expectEqual(4, solution.diameterOfBinaryTree(TreeNode::of({1, 2, null, 3, 4, 5, null, null, 6})));
}
