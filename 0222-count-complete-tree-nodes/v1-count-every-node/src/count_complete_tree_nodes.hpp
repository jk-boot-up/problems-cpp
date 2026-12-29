#pragma once

#include "tree_node.hpp"

class CountCompleteTreeNodes {
public:
    int countNodes(TreeNode* root) {
        return root == nullptr ? 0 : 1 + countNodes(root->left) + countNodes(root->right);
    }
};
