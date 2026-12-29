#include "../src/complete_tree.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static CompleteTree solution;

TEST(examples) {
    expectTrue(solution.isCompleteTree(TreeNode::of({1, 2, 3, 4, 5, 6})));
    expectFalse(solution.isCompleteTree(TreeNode::of({1, 2, 3, 4, 5, null, 7})));
    expectTrue(solution.isCompleteTree(TreeNode::of({1})));
    expectFalse(solution.isCompleteTree(TreeNode::of({1, null, 2})));
    expectFalse(solution.isCompleteTree(TreeNode::of({1, 2, 3, null, null, 4, 5})));
}
