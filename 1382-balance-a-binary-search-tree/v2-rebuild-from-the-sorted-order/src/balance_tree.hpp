#pragma once

#include <numeric>
#include <vector>

#include "tree_node.hpp"

class BalanceTree {
public:
    TreeNode* balanceBST(TreeNode* root) {
        std::vector<TreeNode*> sorted;
        collect(root, sorted);
        return build(sorted, 0, static_cast<int>(sorted.size()) - 1);
    }

private:
    void collect(TreeNode* node, std::vector<TreeNode*>& sorted) {
        if (node == nullptr) return;
        collect(node->left, sorted);
        sorted.push_back(node);
        collect(node->right, sorted);
    }

    TreeNode* build(const std::vector<TreeNode*>& sorted, int from, int to) {
        if (from > to) return nullptr;
        int mid = std::midpoint(from, to);
        TreeNode* root = sorted[mid];
        root->left = build(sorted, from, mid - 1);
        root->right = build(sorted, mid + 1, to);
        return root;
    }
};
