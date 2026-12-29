#pragma once

#include <deque>
#include <iterator>
#include <queue>
#include <vector>

#include "tree_node.hpp"

class ZigzagLevelOrder {
public:
    std::vector<std::vector<int>> zigzagLevelOrder(TreeNode* root) {
        std::vector<std::vector<int>> out;
        if (root == nullptr) return out;
        std::queue<TreeNode*> queue;
        queue.push(root);
        bool leftToRight = true;
        while (!queue.empty()) {
            std::deque<int> level;
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop();
                if (leftToRight) level.push_back(n->val);
                else level.push_front(n->val);
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
            out.emplace_back(level.begin(), level.end());
            leftToRight = !leftToRight;
        }
        return out;
    }
};
