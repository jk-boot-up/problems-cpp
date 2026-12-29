#pragma once

#include <algorithm>

#include "tree_node.hpp"

class MinimumDepth {
public:
    int minDepth(TreeNode* root) {
        if (root == nullptr) return 0;
        int left = minDepth(root->left), right = minDepth(root->right);
        if (left == 0 || right == 0) return 1 + left + right;
        return 1 + std::min(left, right);
    }
};
