#include "../src/count_complete_tree_nodes.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static CountCompleteTreeNodes solution;

TEST(lastLevelPartial) { expectEqual(6, solution.countNodes(TreeNode::of({1, 2, 3, 4, 5, 6}))); }

TEST(perfect) { expectEqual(7, solution.countNodes(TreeNode::of({1, 2, 3, 4, 5, 6, 7}))); }

TEST(empty) { expectEqual(0, solution.countNodes(nullptr)); }
