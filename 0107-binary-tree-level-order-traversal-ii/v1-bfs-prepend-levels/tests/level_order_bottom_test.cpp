#include "../src/level_order_bottom.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static LevelOrderBottom solution;

TEST(examples) {
    expectEqual({{15, 7}, {9, 20}, {3}}, solution.levelOrderBottom(TreeNode::of({3, 9, 20, null, null, 15, 7})));
    expectEqual({}, solution.levelOrderBottom(nullptr));
}
