#pragma once

#include <algorithm>

#include "tree_node.hpp"

class LongestUnivaluePath {
    int best = 0;

public:
    int longestUnivaluePath(TreeNode* root) {
        best = 0;
        arm(root);
        return best;
    }

private:
    int arm(TreeNode* node) {
        if (node == nullptr) return 0;
        int l = arm(node->left), r = arm(node->right);
        l = node->left != nullptr && node->left->val == node->val ? l + 1 : 0;
        r = node->right != nullptr && node->right->val == node->val ? r + 1 : 0;
        best = std::max(best, l + r);
        return std::max(l, r);
    }
};
