#pragma once

#include <stack>

#include "tree_node.hpp"

class RecoverBST {
public:
    void recoverTree(TreeNode* root) {
        TreeNode* first = nullptr;
        TreeNode* second = nullptr;
        TreeNode* prev = nullptr;
        TreeNode* cur = root;
        std::stack<TreeNode*> stack;
        while (cur != nullptr || !stack.empty()) {
            while (cur != nullptr) {
                stack.push(cur);
                cur = cur->left;
            }
            cur = stack.top();
            stack.pop();
            if (prev != nullptr && cur->val < prev->val) {
                if (first == nullptr) first = prev;
                second = cur;
            }
            prev = cur;
            cur = cur->right;
        }
        int t = first->val;
        first->val = second->val;
        second->val = t;
    }
};
