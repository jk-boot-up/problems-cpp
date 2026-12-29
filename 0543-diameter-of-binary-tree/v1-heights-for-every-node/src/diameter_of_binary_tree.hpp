#pragma once

#include <algorithm>

#include "tree_node.hpp"

class DiameterOfBinaryTree {
public:
    int diameterOfBinaryTree(TreeNode* root) {
        if (root == nullptr) return 0;
        int through = height(root->left) + height(root->right);
        return std::max(through, std::max(diameterOfBinaryTree(root->left), diameterOfBinaryTree(root->right)));
    }

private:
    int height(TreeNode* node) { return node == nullptr ? 0 : 1 + std::max(height(node->left), height(node->right)); }
};
