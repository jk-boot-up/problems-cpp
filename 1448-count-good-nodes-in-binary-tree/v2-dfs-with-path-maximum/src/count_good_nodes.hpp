#pragma once

#include <algorithm>
#include <climits>

#include "tree_node.hpp"

class CountGoodNodes {
public:
    int goodNodes(TreeNode* root) { return dfs(root, INT_MIN); }

private:
    int dfs(TreeNode* n, int maxSoFar) {
        if (n == nullptr) return 0;
        int good = n->val >= maxSoFar ? 1 : 0;
        int m = std::max(maxSoFar, n->val);
        return good + dfs(n->left, m) + dfs(n->right, m);
    }
};
