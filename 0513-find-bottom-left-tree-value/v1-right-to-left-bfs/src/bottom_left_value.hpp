#pragma once

#include <queue>

#include "tree_node.hpp"

class BottomLeftValue {
public:
    int findBottomLeftValue(TreeNode* root) {
        std::queue<TreeNode*> queue;
        queue.push(root);
        TreeNode* node = root;
        while (!queue.empty()) {
            node = queue.front();
            queue.pop();
            if (node->right != nullptr) queue.push(node->right);
            if (node->left != nullptr) queue.push(node->left);
        }
        return node->val;
    }
};
