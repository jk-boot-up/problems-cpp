#pragma once

#include <cstdlib>

#include "tree_node.hpp"

class DistributeCoins {
public:
    int distributeCoins(TreeNode* root) {
        if (root == nullptr) return 0;
        return std::abs(balance(root)) + distributeCoins(root->left) + distributeCoins(root->right);
    }

private:
    int balance(TreeNode* node) {
        return node == nullptr ? 0 : node->val - 1 + balance(node->left) + balance(node->right);
    }
};
