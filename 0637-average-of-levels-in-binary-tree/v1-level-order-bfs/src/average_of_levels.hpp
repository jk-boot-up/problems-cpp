#pragma once

#include <iterator>
#include <queue>
#include <vector>

#include "tree_node.hpp"

class AverageOfLevels {
public:
    std::vector<double> averageOfLevels(TreeNode* root) {
        std::vector<double> out;
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            int size = std::ssize(queue);
            long long sum = 0;
            for (int i = 0; i < size; ++i) {
                TreeNode* n = queue.front();
                queue.pop();
                sum += n->val;
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
            out.push_back(static_cast<double>(sum) / size);
        }
        return out;
    }
};
