#include "../src/preorder_traversal.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static PreorderTraversal solution;

TEST(examples) {
    expectEqual({1, 2, 3}, solution.preorderTraversal(TreeNode::of({1, null, 2, 3})));
    expectEqual({1, 2, 4, 5, 3}, solution.preorderTraversal(TreeNode::of({1, 2, 3, 4, 5})));
    expectEqual({}, solution.preorderTraversal(nullptr));
}
