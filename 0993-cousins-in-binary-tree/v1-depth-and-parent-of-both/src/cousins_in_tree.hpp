#pragma once

#include "tree_node.hpp"

class CousinsInTree {
    TreeNode* parentX = nullptr;
    TreeNode* parentY = nullptr;
    int depthX = 0;
    int depthY = 0;

public:
    bool isCousins(TreeNode* root, int x, int y) {
        search(root, nullptr, 0, x, y);
        return depthX == depthY && parentX != parentY;
    }

private:
    void search(TreeNode* node, TreeNode* parent, int depth, int x, int y) {
        if (node == nullptr) return;
        if (node->val == x) {
            parentX = parent;
            depthX = depth;
        }
        if (node->val == y) {
            parentY = parent;
            depthY = depth;
        }
        search(node->left, node, depth + 1, x, y);
        search(node->right, node, depth + 1, x, y);
    }
};
