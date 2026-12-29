#pragma once

#include <algorithm>
#include <stack>
#include <vector>

#include "tree_node.hpp"

class PostorderTraversal {
public:
    std::vector<int> postorderTraversal(TreeNode* root) {
        std::vector<int> out;
        if (root == nullptr) return out;
        std::stack<TreeNode*> stack;
        stack.push(root);
        while (!stack.empty()) {
            TreeNode* n = stack.top();
            stack.pop();
            out.push_back(n->val);  // node, right, left: the reverse of postorder
            if (n->left != nullptr) stack.push(n->left);
            if (n->right != nullptr) stack.push(n->right);
        }
        std::reverse(out.begin(), out.end());
        return out;
    }
};
