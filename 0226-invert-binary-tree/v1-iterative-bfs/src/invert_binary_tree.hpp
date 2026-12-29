#pragma once

#include <queue>

#include "tree_node.hpp"

class InvertBinaryTree {
public:
    TreeNode* invertTree(TreeNode* root) {
        if (root == nullptr) return nullptr;
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            TreeNode* n = queue.front();
            queue.pop();
            TreeNode* t = n->left;
            n->left = n->right;
            n->right = t;
            if (n->left != nullptr) queue.push(n->left);
            if (n->right != nullptr) queue.push(n->right);
        }
        return root;
    }
};
