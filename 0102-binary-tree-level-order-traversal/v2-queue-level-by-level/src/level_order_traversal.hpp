#pragma once

#include <iterator>
#include <queue>
#include <utility>
#include <vector>

#include "tree_node.hpp"

class LevelOrderTraversal {
public:
    std::vector<std::vector<int>> levelOrder(TreeNode* root) {
        std::vector<std::vector<int>> out;
        if (root == nullptr) return out;
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            std::vector<int> level;
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop();
                level.push_back(n->val);
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
            out.push_back(std::move(level));
        }
        return out;
    }
};
