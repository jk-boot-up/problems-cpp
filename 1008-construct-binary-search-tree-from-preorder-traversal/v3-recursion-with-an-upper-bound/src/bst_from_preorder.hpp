#pragma once

#include <climits>
#include <iterator>
#include <vector>

#include "tree_node.hpp"

class BstFromPreorder {
    int next = 0;

public:
    TreeNode* bstFromPreorder(const std::vector<int>& preorder) {
        next = 0;
        return build(preorder, INT_MAX);
    }

private:
    TreeNode* build(const std::vector<int>& values, int bound) {
        if (next == std::ssize(values) || values[next] > bound) return nullptr;
        TreeNode* node = new TreeNode(values[next++]);
        node->left = build(values, node->val);
        node->right = build(values, bound);
        return node;
    }
};
