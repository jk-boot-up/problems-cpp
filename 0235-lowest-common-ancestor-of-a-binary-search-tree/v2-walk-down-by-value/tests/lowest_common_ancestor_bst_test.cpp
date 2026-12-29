#include "../src/lowest_common_ancestor_bst.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static LowestCommonAncestorBST solution;
static TreeNode* root = TreeNode::of({6, 2, 8, 0, 4, 7, 9, null, null, 3, 5});

static TreeNode* node(int v) {
    TreeNode* n = root;
    while (n->val != v) n = v < n->val ? n->left : n->right;
    return n;
}

TEST(examples) {
    expectEqual(6, solution.lowestCommonAncestor(root, node(2), node(8))->val);
    expectEqual(2, solution.lowestCommonAncestor(root, node(2), node(4))->val);
    expectEqual(4, solution.lowestCommonAncestor(root, node(3), node(5))->val);
}
