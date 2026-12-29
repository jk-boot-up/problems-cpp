#include "../src/same_tree.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static SameTree solution;

TEST(same) { expectTrue(solution.isSameTree(TreeNode::of({1, 2, 3}), TreeNode::of({1, 2, 3}))); }

TEST(differentShape) { expectFalse(solution.isSameTree(TreeNode::of({1, 2}), TreeNode::of({1, null, 2}))); }

TEST(differentValues) { expectFalse(solution.isSameTree(TreeNode::of({1, 2, 1}), TreeNode::of({1, 1, 2}))); }
