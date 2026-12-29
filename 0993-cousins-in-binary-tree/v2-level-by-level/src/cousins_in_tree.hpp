#pragma once

#include <iterator>
#include <queue>
#include <vector>

#include "tree_node.hpp"

class CousinsInTree {
public:
    bool isCousins(TreeNode* root, int x, int y) {
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            int found = 0;
            for (int left = std::ssize(queue); left > 0; --left) {
                TreeNode* node = queue.front();
                queue.pop();
                int children = 0;
                for (TreeNode* child : std::vector<TreeNode*>{node->left, node->right}) {
                    if (child == nullptr) continue;
                    queue.push(child);
                    if (child->val == x || child->val == y) ++children;
                }
                if (children == 2) return false;
                found += children;
            }
            if (found > 0) return found == 2;
        }
        return false;
    }
};
