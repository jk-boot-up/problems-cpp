#pragma once

#include "tree_node.hpp"

class SumRootToLeaf {
public:
    int sumNumbers(TreeNode* root) { return dfs(root, 0); }

private:
    int dfs(TreeNode* n, int prefix) {
        if (n == nullptr) return 0;
        int value = prefix * 10 + n->val;
        if (n->left == nullptr && n->right == nullptr) return value;
        return dfs(n->left, value) + dfs(n->right, value);
    }
};
