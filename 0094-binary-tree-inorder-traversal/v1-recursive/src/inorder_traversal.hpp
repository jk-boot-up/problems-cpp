#pragma once

#include <vector>

#include "tree_node.hpp"

class InorderTraversal {
public:
    std::vector<int> inorderTraversal(TreeNode* root) {
        std::vector<int> out;
        walk(root, out);
        return out;
    }

private:
    void walk(TreeNode* n, std::vector<int>& out) {
        if (n == nullptr) return;
        walk(n->left, out);
        out.push_back(n->val);
        walk(n->right, out);
    }
};
