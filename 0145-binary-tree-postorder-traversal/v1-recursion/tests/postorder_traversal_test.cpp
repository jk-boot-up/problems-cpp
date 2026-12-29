#include "../src/postorder_traversal.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static PostorderTraversal solution;

TEST(examples) {
    expectEqual({3, 2, 1}, solution.postorderTraversal(TreeNode::of({1, null, 2, 3})));
    expectEqual({4, 5, 2, 3, 1}, solution.postorderTraversal(TreeNode::of({1, 2, 3, 4, 5})));
    expectEqual({}, solution.postorderTraversal(nullptr));
}
