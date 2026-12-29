#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "tree_node.hpp"

class ZigzagLevelOrder {
public:
    std::vector<std::vector<int>> zigzagLevelOrder(TreeNode* root) {
        std::vector<std::vector<int>> levels;
        collect(root, 0, levels);
        for (int depth = 1; depth < std::ssize(levels); depth += 2)
            std::reverse(levels[depth].begin(), levels[depth].end());
        return levels;
    }

private:
    void collect(TreeNode* node, int depth, std::vector<std::vector<int>>& levels) {
        if (node == nullptr) return;
        if (depth == std::ssize(levels)) levels.emplace_back();
        levels[depth].push_back(node->val);
        collect(node->left, depth + 1, levels);
        collect(node->right, depth + 1, levels);
    }
};
