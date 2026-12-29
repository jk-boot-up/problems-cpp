#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "tree_node.hpp"

class LevelOrderBottom {
public:
    std::vector<std::vector<int>> levelOrderBottom(TreeNode* root) {
        std::vector<std::vector<int>> levels;
        visit(root, 0, levels);
        std::reverse(levels.begin(), levels.end());
        return levels;
    }

private:
    void visit(TreeNode* node, int depth, std::vector<std::vector<int>>& levels) {
        if (node == nullptr) return;
        if (depth == std::ssize(levels)) levels.emplace_back();
        levels[depth].push_back(node->val);
        visit(node->left, depth + 1, levels);
        visit(node->right, depth + 1, levels);
    }
};
