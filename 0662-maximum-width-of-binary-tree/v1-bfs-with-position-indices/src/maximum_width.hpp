#pragma once

#include <algorithm>
#include <iterator>
#include <queue>
#include <utility>

#include "tree_node.hpp"

class MaximumWidth {
public:
    int widthOfBinaryTree(TreeNode* root) {
        std::queue<std::pair<TreeNode*, long long>> queue;  // node, position in its level
        queue.emplace(root, 0);
        long long best = 0;
        while (!queue.empty()) {
            int size = std::ssize(queue);
            long long first = queue.front().second, last = first;
            for (int i = 0; i < size; ++i) {
                TreeNode* n = queue.front().first;
                long long pos = queue.front().second - first;
                queue.pop();
                last = pos;
                if (n->left != nullptr) queue.emplace(n->left, 2 * pos);
                if (n->right != nullptr) queue.emplace(n->right, 2 * pos + 1);
            }
            best = std::max(best, last + 1);
        }
        return static_cast<int>(best);
    }
};
