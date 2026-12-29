#pragma once

#include <stack>
#include <vector>

#include "tree_node.hpp"

class PreorderTraversal {
public:
    std::vector<int> preorderTraversal(TreeNode* root) {
        std::vector<int> out;
        if (root == nullptr) return out;
        std::stack<TreeNode*> stack;
        stack.push(root);
        while (!stack.empty()) {
            TreeNode* n = stack.top();
            stack.pop();
            out.push_back(n->val);
            if (n->right != nullptr) stack.push(n->right);
            if (n->left != nullptr) stack.push(n->left);
        }
        return out;
    }
};
