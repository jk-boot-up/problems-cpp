#pragma once

#include "tree_node.hpp"

class DeleteLeavesWithValue {
    bool changed = false;

public:
    TreeNode* removeLeafNodes(TreeNode* root, int target) {
        do {
            changed = false;
            root = pass(root, target);
        } while (changed);
        return root;
    }

private:
    TreeNode* pass(TreeNode* node, int target) {
        if (node == nullptr) return nullptr;
        if (node->left == nullptr && node->right == nullptr && node->val == target) {
            changed = true;
            return nullptr;
        }
        node->left = pass(node->left, target);
        node->right = pass(node->right, target);
        return node;
    }
};
