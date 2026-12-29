#pragma once

#include "tree_node.hpp"

class BSTToGreaterTree {
    int sum = 0;

public:
    TreeNode* convertBST(TreeNode* root) {
        sum = 0;
        walk(root);
        return root;
    }

private:
    void walk(TreeNode* node) {
        if (node == nullptr) return;
        walk(node->right);
        sum += node->val;
        node->val = sum;
        walk(node->left);
    }
};
