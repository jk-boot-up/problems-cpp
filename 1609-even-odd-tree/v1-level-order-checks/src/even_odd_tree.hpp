#pragma once

#include <climits>
#include <iterator>
#include <queue>

#include "tree_node.hpp"

class EvenOddTree {
public:
    bool isEvenOddTree(TreeNode* root) {
        std::queue<TreeNode*> queue;
        queue.push(root);
        for (int level = 0; !queue.empty(); ++level) {
            bool even = level % 2 == 0;
            long long prev = even ? LLONG_MIN : LLONG_MAX;
            for (int size = std::ssize(queue); size > 0; --size) {
                TreeNode* n = queue.front();
                queue.pop();
                if (even && (n->val % 2 == 0 || n->val <= prev)) return false;
                if (!even && (n->val % 2 == 1 || n->val >= prev)) return false;
                prev = n->val;
                if (n->left != nullptr) queue.push(n->left);
                if (n->right != nullptr) queue.push(n->right);
            }
        }
        return true;
    }
};
