#pragma once

#include <algorithm>

#include "tree_node.hpp"

class DiameterOfBinaryTree {
    int best = 0;

public:
    int diameterOfBinaryTree(TreeNode* root) {
        best = 0;
        height(root);
        return best;
    }

private:
    int height(TreeNode* n) {
        if (n == nullptr) return 0;
        int l = height(n->left), r = height(n->right);
        best = std::max(best, l + r);
        return 1 + std::max(l, r);
    }
};
