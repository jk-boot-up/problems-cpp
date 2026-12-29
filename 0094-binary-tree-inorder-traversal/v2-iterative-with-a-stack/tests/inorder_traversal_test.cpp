#include "../src/inorder_traversal.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static InorderTraversal solution;

TEST(examples) {
    expectEqual({1, 3, 2}, solution.inorderTraversal(TreeNode::of({1, null, 2, 3})));
    expectEqual({4, 2, 5, 1, 3}, solution.inorderTraversal(TreeNode::of({1, 2, 3, 4, 5})));
    expectEqual({}, solution.inorderTraversal(nullptr));
}
