#pragma once

#include "tree_node.hpp"

class FlattenTree {
public:
    void flatten(TreeNode* root) {
        for (TreeNode* cur = root; cur != nullptr; cur = cur->right) {
            if (cur->left != nullptr) {
                TreeNode* rightmost = cur->left;
                while (rightmost->right != nullptr) rightmost = rightmost->right;
                rightmost->right = cur->right;
                cur->right = cur->left;
                cur->left = nullptr;
            }
        }
    }
};
