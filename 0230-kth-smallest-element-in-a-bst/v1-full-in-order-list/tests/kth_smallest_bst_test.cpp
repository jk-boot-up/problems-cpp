#include "../src/kth_smallest_bst.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static KthSmallestBST solution;

TEST(first) { expectEqual(1, solution.kthSmallest(TreeNode::of({3, 1, 4, null, 2}), 1)); }

TEST(third) { expectEqual(3, solution.kthSmallest(TreeNode::of({5, 3, 6, 2, 4, null, null, 1}), 3)); }

TEST(largest) { expectEqual(6, solution.kthSmallest(TreeNode::of({5, 3, 6, 2, 4, null, null, 1}), 6)); }
