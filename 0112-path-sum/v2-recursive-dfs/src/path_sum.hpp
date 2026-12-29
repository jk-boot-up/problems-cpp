#pragma once

#include "tree_node.hpp"

class PathSum {
public:
    bool hasPathSum(TreeNode* root, int targetSum) {
        if (root == nullptr) return false;
        int rest = targetSum - root->val;
        if (root->left == nullptr && root->right == nullptr) return rest == 0;
        return hasPathSum(root->left, rest) || hasPathSum(root->right, rest);
    }
};
