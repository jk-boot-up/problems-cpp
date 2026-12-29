#include "../src/right_side_view.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static RightSideView solution;

TEST(example1) { expectEqual({1, 3, 4}, solution.rightSideView(TreeNode::of({1, 2, 3, null, 5, null, 4}))); }

TEST(leftDeeper) { expectEqual({1, 3, 4, 5}, solution.rightSideView(TreeNode::of({1, 2, 3, 4, null, null, null, 5}))); }

TEST(empty) { expectEqual({}, solution.rightSideView(nullptr)); }
