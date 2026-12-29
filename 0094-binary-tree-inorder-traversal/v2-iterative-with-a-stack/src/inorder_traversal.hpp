#pragma once

#include <stack>
#include <vector>

#include "tree_node.hpp"

class InorderTraversal {
public:
    std::vector<int> inorderTraversal(TreeNode* root) {
        std::vector<int> out;
        std::stack<TreeNode*> stack;
        TreeNode* cur = root;
        while (cur != nullptr || !stack.empty()) {
            while (cur != nullptr) {
                stack.push(cur);
                cur = cur->left;
            }
            cur = stack.top();
            stack.pop();
            out.push_back(cur->val);
            cur = cur->right;
        }
        return out;
    }
};
