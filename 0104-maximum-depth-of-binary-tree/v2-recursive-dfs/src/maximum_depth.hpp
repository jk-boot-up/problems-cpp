#pragma once

#include <algorithm>

#include "tree_node.hpp"

class MaximumDepth {
public:
    int maxDepth(TreeNode* root) {
        if (root == nullptr) return 0;
        return 1 + std::max(maxDepth(root->left), maxDepth(root->right));
    }
};
