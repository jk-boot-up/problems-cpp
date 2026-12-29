#pragma once

#include "tree_node.hpp"

class CountCompleteTreeNodes {
public:
    int countNodes(TreeNode* root) {
        if (root == nullptr) return 0;
        int left = 0, right = 0;
        for (TreeNode* n = root; n != nullptr; n = n->left) ++left;
        for (TreeNode* n = root; n != nullptr; n = n->right) ++right;
        if (left == right) return (1 << left) - 1;
        return 1 + countNodes(root->left) + countNodes(root->right);
    }
};
