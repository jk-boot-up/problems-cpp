#pragma once

#include <deque>
#include <iterator>
#include <queue>
#include <vector>

#include "tree_node.hpp"

class LevelOrderBottom {
public:
    std::vector<std::vector<int>> levelOrderBottom(TreeNode* root) {
        std::deque<std::vector<int>> out;
        if (root == nullptr) return {};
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
            out.push_front(level);
        }
        return {out.begin(), out.end()};
    }
};
