#pragma once

#include "tree_node.hpp"

class InsertIntoBST {
public:
    TreeNode* insertIntoBST(TreeNode* root, int val) {
        TreeNode* node = new TreeNode(val);
        if (root == nullptr) return node;
        TreeNode* n = root;
        while (true) {
            if (val < n->val) {
                if (n->left == nullptr) {
                    n->left = node;
                    break;
                }
                n = n->left;
            } else {
                if (n->right == nullptr) {
                    n->right = node;
                    break;
                }
                n = n->right;
            }
        }
        return root;
    }
};
