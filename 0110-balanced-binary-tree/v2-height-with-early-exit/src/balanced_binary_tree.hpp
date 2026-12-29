#pragma once

#include <algorithm>
#include <cstdlib>

#include "tree_node.hpp"

class BalancedBinaryTree {
public:
    bool isBalanced(TreeNode* root) { return height(root) >= 0; }

private:
    int height(TreeNode* n) {
        if (n == nullptr) return 0;
        int l = height(n->left);
        if (l < 0) return -1;
        int r = height(n->right);
        if (r < 0 || std::abs(l - r) > 1) return -1;
        return 1 + std::max(l, r);
    }
};
