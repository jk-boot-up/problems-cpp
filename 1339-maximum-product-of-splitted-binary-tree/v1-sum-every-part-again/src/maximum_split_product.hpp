#pragma once

#include <algorithm>

#include "tree_node.hpp"

class MaximumSplitProduct {
    long long best = 0;

public:
    int maxProduct(TreeNode* root) {
        best = 0;
        visit(root, sum(root));
        return static_cast<int>(best % 1'000'000'007);
    }

private:
    void visit(TreeNode* node, long long total) {
        if (node == nullptr) return;
        long long part = sum(node);
        best = std::max(best, part * (total - part));
        visit(node->left, total);
        visit(node->right, total);
    }

    long long sum(TreeNode* node) { return node == nullptr ? 0 : node->val + sum(node->left) + sum(node->right); }
};
