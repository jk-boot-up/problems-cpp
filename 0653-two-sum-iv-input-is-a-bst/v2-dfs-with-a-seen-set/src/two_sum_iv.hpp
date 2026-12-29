#pragma once

#include <stack>

#include "my_hash_set.hpp"
#include "tree_node.hpp"

class TwoSumIV {
public:
    bool findTarget(TreeNode* root, int k) {
        MyHashSet<int> seen;
        std::stack<TreeNode*> stack;
        stack.push(root);
        while (!stack.empty()) {
            TreeNode* n = stack.top();
            stack.pop();
            if (seen.contains(k - n->val)) return true;
            seen.insert(n->val);
            if (n->left != nullptr) stack.push(n->left);
            if (n->right != nullptr) stack.push(n->right);
        }
        return false;
    }
};
