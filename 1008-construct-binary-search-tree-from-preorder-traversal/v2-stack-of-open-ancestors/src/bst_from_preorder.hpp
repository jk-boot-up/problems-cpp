#pragma once

#include <iterator>
#include <stack>
#include <vector>

#include "tree_node.hpp"

class BstFromPreorder {
public:
    TreeNode* bstFromPreorder(const std::vector<int>& preorder) {
        TreeNode* root = new TreeNode(preorder[0]);
        std::stack<TreeNode*> stack;
        stack.push(root);
        for (int i = 1; i < std::ssize(preorder); ++i) {
            TreeNode* node = new TreeNode(preorder[i]);
            TreeNode* parent = nullptr;
            while (!stack.empty() && stack.top()->val < node->val) {
                parent = stack.top();
                stack.pop();
            }
            if (parent != nullptr) parent->right = node;
            else stack.top()->left = node;
            stack.push(node);
        }
        return root;
    }
};
