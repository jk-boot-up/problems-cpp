#include "../src/sum_root_to_leaf.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static SumRootToLeaf solution;

TEST(small) { expectEqual(25, solution.sumNumbers(TreeNode::of({1, 2, 3}))); }

TEST(example2) { expectEqual(1026, solution.sumNumbers(TreeNode::of({4, 9, 0, 5, 1}))); }

TEST(single) { expectEqual(7, solution.sumNumbers(TreeNode::of({7}))); }
