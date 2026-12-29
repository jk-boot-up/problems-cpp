#pragma once

#include <algorithm>

#include "tree_node.hpp"

class TreeInfectionTime {
    int minutes = 0;

public:
    int amountOfTime(TreeNode* root, int start) {
        minutes = 0;
        walk(root, start);
        return minutes;
    }

private:
    /** Depth of a subtree without the start (0 for null); otherwise -(distance to the start + 1). */
    int walk(TreeNode* node, int start) {
        if (node == nullptr) return 0;
        int l = walk(node->left, start), r = walk(node->right, start);
        if (node->val == start) {
            minutes = std::max(l, r);
            return -1;
        }
        if (l >= 0 && r >= 0) return std::max(l, r) + 1;
        int distance = -std::min(l, r), other = std::max(l, r);
        minutes = std::max(minutes, distance + other);
        return -(distance + 1);
    }
};
