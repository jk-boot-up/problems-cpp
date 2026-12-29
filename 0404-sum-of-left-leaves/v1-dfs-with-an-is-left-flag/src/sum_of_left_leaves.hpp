#pragma once

#include "tree_node.hpp"

class SumOfLeftLeaves {
public:
    int sumOfLeftLeaves(TreeNode* root) { return dfs(root, false); }

private:
    int dfs(TreeNode* node, bool isLeft) {
        if (node == nullptr) return 0;
        if (node->left == nullptr && node->right == nullptr) return isLeft ? node->val : 0;
        return dfs(node->left, true) + dfs(node->right, false);
    }
};
