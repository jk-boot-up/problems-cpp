#pragma once

#include "tree_node.hpp"

class SymmetricTree {
public:
    bool isSymmetric(TreeNode* root) { return root == nullptr || mirror(root->left, root->right); }

private:
    bool mirror(TreeNode* a, TreeNode* b) {
        if (a == nullptr || b == nullptr) return a == b;
        return a->val == b->val && mirror(a->left, b->right) && mirror(a->right, b->left);
    }
};
