#pragma once

#include <stack>

#include "tree_node.hpp"

class BSTIterator {
    std::stack<TreeNode*> stack;

public:
    explicit BSTIterator(TreeNode* root) { pushLeft(root); }

    int next() {
        TreeNode* n = stack.top();
        stack.pop();
        pushLeft(n->right);
        return n->val;
    }

    bool hasNext() { return !stack.empty(); }

private:
    void pushLeft(TreeNode* n) {
        for (; n != nullptr; n = n->left) stack.push(n);
    }
};
