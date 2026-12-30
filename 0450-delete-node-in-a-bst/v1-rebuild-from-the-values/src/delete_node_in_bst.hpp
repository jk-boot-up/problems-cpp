#pragma once

#include <numeric>
#include <vector>

#include "tree_node.hpp"

class DeleteNodeInBST {
public:
    TreeNode* deleteNode(TreeNode* root, int key) {
        std::vector<int> values;
        collect(root, key, values);
        return build(values, 0, static_cast<int>(values.size()));
    }

private:
    void collect(TreeNode* node, int key, std::vector<int>& values) {
        if (node == nullptr) return;
        collect(node->left, key, values);
        if (node->val != key) values.push_back(node->val);
        collect(node->right, key, values);
    }

    TreeNode* build(const std::vector<int>& values, int from, int end) {
        if (from == end) return nullptr;
        int middle = std::midpoint(from, end);
        TreeNode* node = new TreeNode(values[middle]);
        node->left = build(values, from, middle);
        node->right = build(values, middle + 1, end);
        return node;
    }
};
