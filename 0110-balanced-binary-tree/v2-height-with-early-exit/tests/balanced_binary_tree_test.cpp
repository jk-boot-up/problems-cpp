#include "../src/balanced_binary_tree.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static BalancedBinaryTree solution;

TEST(examples) {
    expectTrue(solution.isBalanced(TreeNode::of({3, 9, 20, null, null, 15, 7})));
    expectFalse(solution.isBalanced(TreeNode::of({1, 2, 2, 3, 3, null, null, 4, 4})));
    expectTrue(solution.isBalanced(nullptr));
}
