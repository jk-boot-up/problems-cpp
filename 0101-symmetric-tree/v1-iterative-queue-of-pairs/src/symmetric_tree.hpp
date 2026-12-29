#pragma once

#include <queue>

#include "tree_node.hpp"

class SymmetricTree {
public:
    bool isSymmetric(TreeNode* root) {
        if (root == nullptr) return true;
        std::queue<TreeNode*> queue;
        queue.push(root->left);
        queue.push(root->right);
        while (!queue.empty()) {
            TreeNode* a = queue.front();
            queue.pop();
            TreeNode* b = queue.front();
            queue.pop();
            if (a == nullptr && b == nullptr) continue;
            if (a == nullptr || b == nullptr || a->val != b->val) return false;
            queue.push(a->left);
            queue.push(b->right);
            queue.push(a->right);
            queue.push(b->left);
        }
        return true;
    }
};
