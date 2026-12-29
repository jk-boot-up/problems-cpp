#pragma once

#include <algorithm>
#include <vector>

#include "tree_node.hpp"

class HouseRobberIII {
public:
    int rob(TreeNode* root) {
        std::vector<int> r = dfs(root);
        return std::max(r[0], r[1]);
    }

private:
    /** Returns {best if this node is robbed, best if it is not}. */
    std::vector<int> dfs(TreeNode* n) {
        if (n == nullptr) return {0, 0};
        std::vector<int> l = dfs(n->left);
        std::vector<int> r = dfs(n->right);
        int take = n->val + l[1] + r[1];
        int skip = std::max(l[0], l[1]) + std::max(r[0], r[1]);
        return {take, skip};
    }
};
