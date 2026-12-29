#pragma once

#include <algorithm>
#include <cstdlib>

#include "tree_node.hpp"

class BalancedBinaryTree {
public:
    bool isBalanced(TreeNode* root) {
        if (root == nullptr) return true;
        if (std::abs(height(root->left) - height(root->right)) > 1) return false;
        return isBalanced(root->left) && isBalanced(root->right);
    }

private:
    int height(TreeNode* node) { return node == nullptr ? 0 : 1 + std::max(height(node->left), height(node->right)); }
};
