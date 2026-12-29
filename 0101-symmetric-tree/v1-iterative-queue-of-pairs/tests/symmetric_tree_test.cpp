#include "../src/symmetric_tree.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static SymmetricTree solution;

TEST(symmetric) { expectTrue(solution.isSymmetric(TreeNode::of({1, 2, 2, 3, 4, 4, 3}))); }

TEST(notSymmetric) { expectFalse(solution.isSymmetric(TreeNode::of({1, 2, 2, null, 3, null, 3}))); }

TEST(single) { expectTrue(solution.isSymmetric(TreeNode::of({1}))); }
