#pragma once

#include <stack>

#include "tree_node.hpp"

class SumOfLeftLeaves {
public:
    int sumOfLeftLeaves(TreeNode* root) {
        int sum = 0;
        std::stack<TreeNode*> stack;
        stack.push(root);
        while (!stack.empty()) {
            TreeNode* node = stack.top();
            stack.pop();
            TreeNode* left = node->left;
            if (left != nullptr && left->left == nullptr && left->right == nullptr) sum += left->val;
            if (node->right != nullptr) stack.push(node->right);
            if (left != nullptr) stack.push(left);
        }
        return sum;
    }
};
