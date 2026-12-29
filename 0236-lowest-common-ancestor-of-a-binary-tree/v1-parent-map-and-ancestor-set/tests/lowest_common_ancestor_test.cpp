#include "../src/lowest_common_ancestor.hpp"

#include "../src/tree_node.hpp"
#include "check.hpp"

static LowestCommonAncestor solution;

static TreeNode* find(TreeNode* n, int val) {
    if (n == nullptr || n->val == val) return n;
    TreeNode* l = find(n->left, val);
    return l != nullptr ? l : find(n->right, val);
}

static TreeNode* root = TreeNode::of({3, 5, 1, 6, 2, 0, 8, null, null, 7, 4});

TEST(differentSides) { expectEqual(3, solution.lowestCommonAncestor(root, find(root, 5), find(root, 1))->val); }

TEST(ancestorOfItself) { expectEqual(5, solution.lowestCommonAncestor(root, find(root, 5), find(root, 4))->val); }

TEST(deepPair) { expectEqual(2, solution.lowestCommonAncestor(root, find(root, 7), find(root, 4))->val); }
