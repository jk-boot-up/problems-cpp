#pragma once

#include "tree_node.hpp"

class UnivaluedTree {
public:
    bool isUnivalTree(TreeNode* root) { return all(root, root->val); }

private:
    bool all(TreeNode* node, int value) {
        return node == nullptr || (node->val == value && all(node->left, value) && all(node->right, value));
    }
};
