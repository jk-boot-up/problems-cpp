#pragma once

#include "tree_node.hpp"

class PathSumIII {
public:
    int pathSum(TreeNode* root, int targetSum) {
        if (root == nullptr) return 0;
        return from(root, targetSum) + pathSum(root->left, targetSum) + pathSum(root->right, targetSum);
    }

private:
    int from(TreeNode* node, long long left) {
        if (node == nullptr) return 0;
        left -= node->val;
        return (left == 0 ? 1 : 0) + from(node->left, left) + from(node->right, left);
    }
};
