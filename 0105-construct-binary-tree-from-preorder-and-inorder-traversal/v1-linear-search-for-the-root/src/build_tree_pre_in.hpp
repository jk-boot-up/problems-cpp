#pragma once

#include <vector>

#include "tree_node.hpp"

class BuildTreePreIn {
    int next = 0;

public:
    TreeNode* buildTree(const std::vector<int>& preorder, const std::vector<int>& inorder) {
        next = 0;
        return build(preorder, inorder, 0, static_cast<int>(inorder.size()) - 1);
    }

private:
    TreeNode* build(const std::vector<int>& preorder, const std::vector<int>& inorder, int lo, int hi) {
        if (lo > hi) return nullptr;
        TreeNode* root = new TreeNode(preorder[next++]);
        int m = lo;
        while (inorder[m] != root->val) ++m;
        root->left = build(preorder, inorder, lo, m - 1);
        root->right = build(preorder, inorder, m + 1, hi);
        return root;
    }
};
