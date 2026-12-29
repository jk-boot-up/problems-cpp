#pragma once

#include <stack>
#include <vector>

#include "tree_node.hpp"

class PostorderTraversal {
public:
    std::vector<int> postorderTraversal(TreeNode* root) {
        std::vector<int> out;
        std::stack<TreeNode*> stack;
        TreeNode* node = root;
        TreeNode* last = nullptr;
        while (node != nullptr || !stack.empty()) {
            while (node != nullptr) {
                stack.push(node);
                node = node->left;
            }
            TreeNode* top = stack.top();
            if (top->right != nullptr && top->right != last) {
                node = top->right;
                continue;
            }
            last = stack.top();
            stack.pop();
            out.push_back(last->val);
        }
        return out;
    }
};
