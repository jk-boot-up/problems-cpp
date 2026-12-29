#pragma once

#include <iterator>
#include <queue>
#include <vector>

#include "tree_node.hpp"

class RightSideView {
public:
    std::vector<int> rightSideView(TreeNode* root) {
        std::vector<int> out;
        if (root == nullptr) return out;
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop();
                if (size == 1) out.push_back(n->val);
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
        }
        return out;
    }
};
