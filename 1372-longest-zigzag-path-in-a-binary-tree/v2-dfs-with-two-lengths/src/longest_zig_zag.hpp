#pragma once

#include <algorithm>

#include "tree_node.hpp"

class LongestZigZag {
    int best = 0;

public:
    int longestZigZag(TreeNode* root) {
        best = 0;
        dfs(root, 0, 0);
        return best;
    }

private:
    /** left: length of a zigzag that arrived here by a left move; right: by a right move. */
    void dfs(TreeNode* n, int left, int right) {
        if (n == nullptr) return;
        best = std::max(best, std::max(left, right));
        dfs(n->left, right + 1, 0);
        dfs(n->right, 0, left + 1);
    }
};
