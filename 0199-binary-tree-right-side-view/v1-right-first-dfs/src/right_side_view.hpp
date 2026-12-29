#pragma once

#include <iterator>
#include <vector>

#include "tree_node.hpp"

class RightSideView {
public:
    std::vector<int> rightSideView(TreeNode* root) {
        std::vector<int> out;
        dfs(root, 0, out);
        return out;
    }

private:
    void dfs(TreeNode* n, int depth, std::vector<int>& out) {
        if (n == nullptr) return;
        if (depth == std::ssize(out)) out.push_back(n->val);
        dfs(n->right, depth + 1, out);
        dfs(n->left, depth + 1, out);
    }
};
