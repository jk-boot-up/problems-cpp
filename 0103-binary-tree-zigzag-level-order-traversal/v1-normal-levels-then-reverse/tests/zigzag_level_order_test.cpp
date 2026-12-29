#include "../src/zigzag_level_order.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static ZigzagLevelOrder solution;

TEST(example) {
    expectEqual({{3}, {20, 9}, {15, 7}}, solution.zigzagLevelOrder(TreeNode::of({3, 9, 20, null, null, 15, 7})));
}

TEST(fourLevels) {
    expectEqual({{1}, {3, 2}, {4, 5, 6, 7}, {8}}, solution.zigzagLevelOrder(TreeNode::of({1, 2, 3, 4, 5, 6, 7, 8})));
}

TEST(empty) { expectEqual({}, solution.zigzagLevelOrder(nullptr)); }
