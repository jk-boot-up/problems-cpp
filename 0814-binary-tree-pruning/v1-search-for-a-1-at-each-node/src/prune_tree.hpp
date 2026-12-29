#pragma once

#include "tree_node.hpp"

class PruneTree {
public:
    TreeNode* pruneTree(TreeNode* root) {
        if (!containsOne(root)) return nullptr;
        root->left = pruneTree(root->left);
        root->right = pruneTree(root->right);
        return root;
    }

private:
    bool containsOne(TreeNode* node) {
        return node != nullptr && (node->val == 1 || containsOne(node->left) || containsOne(node->right));
    }
};
