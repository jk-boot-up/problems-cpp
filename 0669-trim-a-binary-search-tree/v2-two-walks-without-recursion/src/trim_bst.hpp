#pragma once

#include "tree_node.hpp"

class TrimBST {
public:
    TreeNode* trimBST(TreeNode* root, int low, int high) {
        while (root != nullptr && (root->val < low || root->val > high))
            root = root->val < low ? root->right : root->left;
        for (TreeNode* node = root; node != nullptr; node = node->left)
            while (node->left != nullptr && node->left->val < low) node->left = node->left->right;
        for (TreeNode* node = root; node != nullptr; node = node->right)
            while (node->right != nullptr && node->right->val > high) node->right = node->right->left;
        return root;
    }
};
