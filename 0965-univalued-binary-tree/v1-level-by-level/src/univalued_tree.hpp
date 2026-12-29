#pragma once

#include <queue>

#include "tree_node.hpp"

class UnivaluedTree {
public:
    bool isUnivalTree(TreeNode* root) {
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            TreeNode* node = queue.front();
            queue.pop();
            if (node->val != root->val) return false;
            if (node->left != nullptr) queue.push(node->left);
            if (node->right != nullptr) queue.push(node->right);
        }
        return true;
    }
};
