#pragma once

#include <iterator>
#include <vector>

#include "tree_node.hpp"

class AverageOfLevels {
public:
    std::vector<double> averageOfLevels(TreeNode* root) {
        std::vector<std::vector<double>> levels;
        visit(root, 0, levels);
        std::vector<double> out;
        for (const std::vector<double>& level : levels) out.push_back(level[0] / level[1]);
        return out;
    }

private:
    void visit(TreeNode* node, int depth, std::vector<std::vector<double>>& levels) {
        if (node == nullptr) return;
        if (depth == std::ssize(levels)) levels.push_back(std::vector<double>(2));
        levels[depth][0] += node->val;
        ++levels[depth][1];
        visit(node->left, depth + 1, levels);
        visit(node->right, depth + 1, levels);
    }
};
