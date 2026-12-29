#pragma once

#include <stack>

#include "tree_node.hpp"

class KthSmallestBST {
public:
    int kthSmallest(TreeNode* root, int k) {
        std::stack<TreeNode*> stack;
        TreeNode* n = root;
        while (true) {
            for (; n != nullptr; n = n->left) stack.push(n);
            n = stack.top();
            stack.pop();
            if (--k == 0) return n->val;
            n = n->right;
        }
    }
};
