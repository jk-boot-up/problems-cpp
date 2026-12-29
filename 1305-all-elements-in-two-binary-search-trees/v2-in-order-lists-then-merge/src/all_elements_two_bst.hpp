#pragma once

#include <iterator>
#include <stack>
#include <vector>

#include "tree_node.hpp"

class AllElementsTwoBST {
public:
    std::vector<int> getAllElements(TreeNode* root1, TreeNode* root2) {
        std::vector<int> a = inorder(root1);
        std::vector<int> b = inorder(root2);
        std::vector<int> out;
        int i = 0, j = 0;
        while (i < std::ssize(a) || j < std::ssize(b)) {
            if (j == std::ssize(b) || (i < std::ssize(a) && a[i] <= b[j])) out.push_back(a[i++]);
            else out.push_back(b[j++]);
        }
        return out;
    }

private:
    std::vector<int> inorder(TreeNode* root) {
        std::vector<int> out;
        std::stack<TreeNode*> stack;
        for (TreeNode* cur = root; cur != nullptr || !stack.empty();) {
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
