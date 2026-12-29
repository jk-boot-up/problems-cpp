#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "tree_node.hpp"

class MaximumWidth {
    std::vector<long long> first;
    long long widest = 0;

public:
    int widthOfBinaryTree(TreeNode* root) {
        first = {};
        widest = 0;
        visit(root, 0, 0);
        return static_cast<int>(widest);
    }

private:
    void visit(TreeNode* node, int depth, long long position) {
        if (node == nullptr) return;
        if (depth == std::ssize(first)) first.push_back(position);
        long long offset = position - first[depth];
        widest = std::max(widest, offset + 1);
        visit(node->left, depth + 1, 2 * position);
        visit(node->right, depth + 1, 2 * position + 1);
    }
};
