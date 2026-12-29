#pragma once

#include <queue>

#include "tree_node.hpp"

class SameTree {
public:
    bool isSameTree(TreeNode* p, TreeNode* q) {
        std::queue<TreeNode*> queue;
        queue.push(p);
        queue.push(q);
        while (!queue.empty()) {
            TreeNode* a = queue.front();
            queue.pop();
            TreeNode* b = queue.front();
            queue.pop();
            if (a == nullptr && b == nullptr) continue;
            if (a == nullptr || b == nullptr || a->val != b->val) return false;
            queue.push(a->left);
            queue.push(b->left);
            queue.push(a->right);
            queue.push(b->right);
        }
        return true;
    }
};
