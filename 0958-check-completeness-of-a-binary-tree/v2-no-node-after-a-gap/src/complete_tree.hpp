#pragma once

#include <deque>

#include "tree_node.hpp"

class CompleteTree {
public:
    bool isCompleteTree(TreeNode* root) {
        std::deque<TreeNode*> queue;  // allows null
        queue.push_back(root);
        while (queue.front() != nullptr) {
            TreeNode* node = queue.front();
            queue.pop_front();
            queue.push_back(node->left);
            queue.push_back(node->right);
        }
        for (TreeNode* node : queue)
            if (node != nullptr) return false;
        return true;
    }
};
