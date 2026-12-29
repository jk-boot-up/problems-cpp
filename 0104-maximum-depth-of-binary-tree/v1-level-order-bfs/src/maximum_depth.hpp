#pragma once

#include <iterator>
#include <queue>

#include "tree_node.hpp"

class MaximumDepth {
public:
    int maxDepth(TreeNode* root) {
        if (root == nullptr) return 0;
        std::queue<TreeNode*> queue;
        queue.push(root);
        int depth = 0;
        while (!queue.empty()) {
            ++depth;
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop();
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
        }
        return depth;
    }
};
