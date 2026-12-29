#pragma once

#include <algorithm>

#include "tree_node.hpp"

class LongestZigZag {
public:
    int longestZigZag(TreeNode* root) {
        if (root == nullptr) return 0;
        int here = std::max(walk(root, true), walk(root, false));
        return std::max(here, std::max(longestZigZag(root->left), longestZigZag(root->right)));
    }

private:
    int walk(TreeNode* node, bool left) {
        int steps = -1;
        for (; node != nullptr; left = !left, ++steps) node = left ? node->left : node->right;
        return steps;
    }
};
