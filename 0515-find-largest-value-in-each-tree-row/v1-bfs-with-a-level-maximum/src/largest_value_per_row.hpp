#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <queue>
#include <vector>

#include "tree_node.hpp"

class LargestValuePerRow {
public:
    std::vector<int> largestValues(TreeNode* root) {
        std::vector<int> out;
        if (root == nullptr) return out;
        std::queue<TreeNode*> queue;
        queue.push(root);
        while (!queue.empty()) {
            int best = INT_MIN;
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop();
                best = std::max(best, n->val);
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
            out.push_back(best);
        }
        return out;
    }
};
