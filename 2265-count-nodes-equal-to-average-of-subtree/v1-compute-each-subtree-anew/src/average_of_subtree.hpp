#pragma once

#include "tree_node.hpp"

class AverageOfSubtree {
public:
    int averageOfSubtree(TreeNode* root) {
        if (root == nullptr) return 0;
        int own = root->val == sum(root) / size(root) ? 1 : 0;
        return own + averageOfSubtree(root->left) + averageOfSubtree(root->right);
    }

private:
    int sum(TreeNode* node) { return node == nullptr ? 0 : node->val + sum(node->left) + sum(node->right); }

    int size(TreeNode* node) { return node == nullptr ? 0 : 1 + size(node->left) + size(node->right); }
};
