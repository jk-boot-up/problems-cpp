#include "../src/minimum_difference_bst.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static MinimumDifferenceBST solution;

TEST(example1) { expectEqual(1, solution.getMinimumDifference(TreeNode::of({4, 2, 6, 1, 3}))); }

TEST(example2) { expectEqual(1, solution.getMinimumDifference(TreeNode::of({1, 0, 48, null, null, 12, 49}))); }

TEST(twoNodes) { expectEqual(7, solution.getMinimumDifference(TreeNode::of({10, 3}))); }
