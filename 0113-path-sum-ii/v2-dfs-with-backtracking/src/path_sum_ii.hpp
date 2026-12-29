#pragma once

#include <vector>

#include "tree_node.hpp"

class PathSumII {
public:
    std::vector<std::vector<int>> pathSum(TreeNode* root, int targetSum) {
        std::vector<std::vector<int>> out;
        std::vector<int> path;
        dfs(root, targetSum, path, out);
        return out;
    }

private:
    void dfs(TreeNode* n, int remaining, std::vector<int>& path, std::vector<std::vector<int>>& out) {
        if (n == nullptr) return;
        path.push_back(n->val);
        remaining -= n->val;
        if (n->left == nullptr && n->right == nullptr && remaining == 0) out.push_back(path);
        dfs(n->left, remaining, path, out);
        dfs(n->right, remaining, path, out);
        path.pop_back();
    }
};
