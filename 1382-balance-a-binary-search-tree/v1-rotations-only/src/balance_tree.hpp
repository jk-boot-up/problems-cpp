#pragma once

#include <bit>

#include "tree_node.hpp"

class BalanceTree {
public:
    TreeNode* balanceBST(TreeNode* root) {
        TreeNode* top = new TreeNode(0);
        top->right = root;
        int size = 0;
        for (TreeNode* tail = top; tail->right != nullptr;) {
            TreeNode* node = tail->right;
            TreeNode* left = node->left;
            if (left == nullptr) {
                tail = node;
                ++size;
            } else {
                node->left = left->right;  // rotate right
                left->right = node;
                tail->right = left;
            }
        }
        int full = static_cast<int>(std::bit_floor(static_cast<unsigned>(size + 1))) - 1;  // largest perfect tree
        fold(top, size - full);
        for (int count = full / 2; count > 0; count /= 2) fold(top, count);
        return top->right;
    }

private:
    void fold(TreeNode* top, int count) {
        TreeNode* above = top;
        for (int i = 0; i < count; ++i) {
            TreeNode* node = above->right;
            TreeNode* next = node->right;
            node->right = next->left;  // rotate left
            next->left = node;
            above->right = next;
            above = next;
        }
    }
};
