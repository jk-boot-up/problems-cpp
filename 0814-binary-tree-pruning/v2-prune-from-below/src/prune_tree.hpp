#pragma once

#include "tree_node.hpp"

class PruneTree {
public:
    TreeNode* pruneTree(TreeNode* root) {
        if (root == nullptr) return nullptr;
        root->left = pruneTree(root->left);
        root->right = pruneTree(root->right);
        return root->val == 0 && root->left == nullptr && root->right == nullptr ? nullptr : root;
    }
};
