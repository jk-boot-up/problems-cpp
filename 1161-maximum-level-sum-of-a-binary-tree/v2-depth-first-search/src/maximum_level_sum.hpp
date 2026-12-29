#pragma once

#include <iterator>
#include <vector>

#include "tree_node.hpp"

class MaximumLevelSum {
public:
    int maxLevelSum(TreeNode* root) {
        std::vector<int> sums;
        visit(root, 0, sums);
        int best = 0;
        for (int i = 1; i < std::ssize(sums); ++i)
            if (sums[i] > sums[best]) best = i;
        return best + 1;
    }

private:
    void visit(TreeNode* node, int depth, std::vector<int>& sums) {
        if (node == nullptr) return;
        if (depth == std::ssize(sums)) sums.push_back(0);
        sums[depth] = sums[depth] + node->val;
        visit(node->left, depth + 1, sums);
        visit(node->right, depth + 1, sums);
    }
};
