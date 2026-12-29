#include "../src/bst_from_preorder.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static BstFromPreorder solution;

TEST(examples) {
    expectEqual(TreeNode::toList(TreeNode::of({8, 5, 10, 1, 7, null, 12})),
                TreeNode::toList(solution.bstFromPreorder({8, 5, 1, 7, 10, 12})));
    expectEqual(TreeNode::toList(TreeNode::of({1, null, 3})), TreeNode::toList(solution.bstFromPreorder({1, 3})));
    expectEqual(TreeNode::toList(TreeNode::of({3, 2, null, 1})), TreeNode::toList(solution.bstFromPreorder({3, 2, 1})));
}
