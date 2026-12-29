#pragma once

#include <algorithm>

#include "tree_node.hpp"

class HouseRobberIII {
public:
    int rob(TreeNode* root) {
        if (root == nullptr) return 0;
        int with = root->val;
        if (root->left != nullptr) with += rob(root->left->left) + rob(root->left->right);
        if (root->right != nullptr) with += rob(root->right->left) + rob(root->right->right);
        return std::max(with, rob(root->left) + rob(root->right));
    }
};
