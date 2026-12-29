#pragma once

#include <iterator>
#include <vector>

#include "tree_node.hpp"

class FlattenTree {
public:
    void flatten(TreeNode* root) {
        std::vector<TreeNode*> order;
        preorder(root, order);
        for (int i = 0; i < std::ssize(order); ++i) {
            order[i]->left = nullptr;
            order[i]->right = i + 1 < std::ssize(order) ? order[i + 1] : nullptr;
        }
    }

private:
    void preorder(TreeNode* n, std::vector<TreeNode*>& out) {
        if (n == nullptr) return;
        out.push_back(n);
        preorder(n->left, out);
        preorder(n->right, out);
    }
};
