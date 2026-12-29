#pragma once

#include <climits>
#include <iterator>
#include <queue>

#include "tree_node.hpp"

class MaximumLevelSum {
public:
    int maxLevelSum(TreeNode* root) {
        std::queue<TreeNode*> queue;
        queue.push(root);
        int best = INT_MIN, bestLevel = 0;
        for (int level = 1; !queue.empty(); ++level) {
            int sum = 0;
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop();
                sum += n->val;
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
            if (sum > best) {
                best = sum;
                bestLevel = level;
            }
        }
        return bestLevel;
    }
};
