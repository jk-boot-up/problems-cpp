#pragma once

#include <algorithm>
#include <vector>

#include "tree_node.hpp"

class MaximumSplitProduct {
public:
    int maxProduct(TreeNode* root) {
        std::vector<int> sums;
        long long total = sum(root, sums), best = 0;
        for (int part : sums) best = std::max(best, part * (total - part));
        return static_cast<int>(best % 1'000'000'007);
    }

private:
    int sum(TreeNode* node, std::vector<int>& sums) {
        if (node == nullptr) return 0;
        int s = node->val + sum(node->left, sums) + sum(node->right, sums);
        sums.push_back(s);
        return s;
    }
};
