#pragma once

#include "tree_node.hpp"

class DeleteLeavesWithValue {
public:
    TreeNode* removeLeafNodes(TreeNode* root, int target) {
        if (root == nullptr) return nullptr;
        root->left = removeLeafNodes(root->left, target);
        root->right = removeLeafNodes(root->right, target);
        return root->left == nullptr && root->right == nullptr && root->val == target ? nullptr : root;
    }
};
