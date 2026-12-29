#pragma once

#include <algorithm>
#include <climits>
#include <cstdlib>
#include <iterator>
#include <vector>

#include "tree_node.hpp"

class MinimumDifferenceBST {
public:
    int getMinimumDifference(TreeNode* root) {
        std::vector<int> values;
        collect(root, values);
        int best = INT_MAX;
        for (int i = 0; i < std::ssize(values); ++i)
            for (int j = i + 1; j < std::ssize(values); ++j) best = std::min(best, std::abs(values[i] - values[j]));
        return best;
    }

private:
    void collect(TreeNode* node, std::vector<int>& values) {
        if (node == nullptr) return;
        values.push_back(node->val);
        collect(node->left, values);
        collect(node->right, values);
    }
};
