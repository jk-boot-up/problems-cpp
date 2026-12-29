#pragma once

#include <algorithm>

#include "tree_node.hpp"

class MaximumPathSum {
public:
    int maxPathSum(TreeNode* root) {
        int best = root->val + std::max(0, down(root->left)) + std::max(0, down(root->right));
        if (root->left != nullptr) best = std::max(best, maxPathSum(root->left));
        if (root->right != nullptr) best = std::max(best, maxPathSum(root->right));
        return best;
    }

private:
    int down(TreeNode* node) {
        if (node == nullptr) return 0;
        return node->val + std::max(0, std::max(down(node->left), down(node->right)));
    }
};
