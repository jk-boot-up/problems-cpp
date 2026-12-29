#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

#include "tree_node.hpp"

class MinimumDistanceBST {
public:
    int minDiffInBST(TreeNode* root) {
        std::vector<int> values;
        collect(root, values);
        int best = INT_MAX;
        for (int i = 1; i < std::ssize(values); ++i) best = std::min(best, values[i] - values[i - 1]);
        return best;
    }

private:
    void collect(TreeNode* node, std::vector<int>& values) {
        if (node == nullptr) return;
        collect(node->left, values);
        values.push_back(node->val);
        collect(node->right, values);
    }
};
