#pragma once

#include <stack>
#include <utility>

#include "tree_node.hpp"

class MergeTwoBinaryTrees {
    struct Pair {
        TreeNode* a;
        TreeNode* b;
    };

public:
    TreeNode* mergeTrees(TreeNode* root1, TreeNode* root2) {
        if (root1 == nullptr) return root2;
        if (root2 == nullptr) return root1;
        std::stack<Pair> stack;
        stack.push(Pair{root1, root2});
        while (!stack.empty()) {
            Pair p = std::move(stack.top());
            stack.pop();
            p.a->val += p.b->val;
            if (p.a->right == nullptr) p.a->right = p.b->right;
            else if (p.b->right != nullptr) stack.push(Pair{p.a->right, p.b->right});
            if (p.a->left == nullptr) p.a->left = p.b->left;
            else if (p.b->left != nullptr) stack.push(Pair{p.a->left, p.b->left});
        }
        return root1;
    }
};
