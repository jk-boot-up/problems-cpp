#include "../src/vertical_traversal.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static VerticalTraversal solution;

TEST(examples) {
    expectEqual({{9}, {3, 15}, {20}, {7}}, solution.verticalTraversal(TreeNode::of({3, 9, 20, null, null, 15, 7})));
    expectEqual({{4}, {2}, {1, 5, 6}, {3}, {7}}, solution.verticalTraversal(TreeNode::of({1, 2, 3, 4, 5, 6, 7})));
    expectEqual({{4}, {2}, {1, 5, 6}, {3}, {7}}, solution.verticalTraversal(TreeNode::of({1, 2, 3, 4, 6, 5, 7})));
}
