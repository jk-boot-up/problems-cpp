#pragma once

#include "tree_node.hpp"

class SearchInBST {
public:
    TreeNode* searchBST(TreeNode* root, int val) {
        if (root == nullptr || root->val == val) return root;
        return searchBST(val < root->val ? root->left : root->right, val);
    }
};
