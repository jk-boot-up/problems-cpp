#pragma once

#include <algorithm>
#include <climits>

#include "tree_node.hpp"

class MaximumPathSum {
    int best = 0;

public:
    int maxPathSum(TreeNode* root) {
        best = INT_MIN;
        gain(root);
        return best;
    }

private:
    int gain(TreeNode* n) {
        if (n == nullptr) return 0;
        int left = std::max(0, gain(n->left));
        int right = std::max(0, gain(n->right));
        best = std::max(best, n->val + left + right);
        return n->val + std::max(left, right);
    }
};
