#pragma once

#include <cstdlib>

#include "tree_node.hpp"

class DistributeCoins {
    int moves = 0;

public:
    int distributeCoins(TreeNode* root) {
        moves = 0;
        surplus(root);
        return moves;
    }

private:
    int surplus(TreeNode* node) {
        if (node == nullptr) return 0;
        int l = surplus(node->left), r = surplus(node->right);
        moves += std::abs(l) + std::abs(r);
        return node->val - 1 + l + r;
    }
};
