#pragma once

#include <algorithm>

#include "tree_node.hpp"

class LongestUnivaluePath {
public:
    int longestUnivaluePath(TreeNode* root) {
        if (root == nullptr) return 0;
        int here = arm(root->left, root->val) + arm(root->right, root->val);
        return std::max(here, std::max(longestUnivaluePath(root->left), longestUnivaluePath(root->right)));
    }

private:
    int arm(TreeNode* node, int value) {
        if (node == nullptr || node->val != value) return 0;
        return 1 + std::max(arm(node->left, value), arm(node->right, value));
    }
};
