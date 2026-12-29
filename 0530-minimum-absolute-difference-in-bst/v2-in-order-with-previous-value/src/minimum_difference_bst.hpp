#pragma once

#include <algorithm>
#include <climits>
#include <optional>

#include "tree_node.hpp"

class MinimumDifferenceBST {
    std::optional<int> prev;
    int best = 0;

public:
    int getMinimumDifference(TreeNode* root) {
        prev = std::nullopt;
        best = INT_MAX;
        inorder(root);
        return best;
    }

private:
    void inorder(TreeNode* n) {
        if (n == nullptr) return;
        inorder(n->left);
        if (prev.has_value()) best = std::min(best, n->val - (*prev));
        prev = n->val;
        inorder(n->right);
    }
};
