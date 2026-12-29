#pragma once

#include "tree_node.hpp"

class SearchInBST {
public:
    TreeNode* searchBST(TreeNode* root, int val) {
        TreeNode* n = root;
        while (n != nullptr && n->val != val) n = val < n->val ? n->left : n->right;
        return n;
    }
};
