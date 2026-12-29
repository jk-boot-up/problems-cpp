#include "../src/level_order_traversal.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static LevelOrderTraversal solution;

TEST(example) {
    expectEqual({{3}, {9, 20}, {15, 7}}, solution.levelOrder(TreeNode::of({3, 9, 20, null, null, 15, 7})));
}

TEST(empty) { expectEqual({}, solution.levelOrder(nullptr)); }
