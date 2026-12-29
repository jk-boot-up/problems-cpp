#pragma once

#include "tree_node.hpp"

class CompleteTree {
public:
    bool isCompleteTree(TreeNode* root) { return fits(root, 1, size(root)); }

private:
    bool fits(TreeNode* node, int place, int size) {
        if (node == nullptr) return true;
        return place <= size && fits(node->left, 2 * place, size) && fits(node->right, 2 * place + 1, size);
    }

    int size(TreeNode* node) { return node == nullptr ? 0 : 1 + size(node->left) + size(node->right); }
};
