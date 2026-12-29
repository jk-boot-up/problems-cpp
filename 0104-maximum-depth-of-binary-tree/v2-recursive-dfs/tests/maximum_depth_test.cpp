#include "../src/maximum_depth.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static MaximumDepth solution;

TEST(balanced) { expectEqual(3, solution.maxDepth(TreeNode::of({3, 9, 20, null, null, 15, 7}))); }

TEST(rightOnly) { expectEqual(2, solution.maxDepth(TreeNode::of({1, null, 2}))); }

TEST(empty) { expectEqual(0, solution.maxDepth(nullptr)); }
