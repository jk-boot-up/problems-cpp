#pragma once

#include <vector>

#include "tree_node.hpp"

class PreorderTraversal {
public:
    std::vector<int> preorderTraversal(TreeNode* root) {
        std::vector<int> out;
        visit(root, out);
        return out;
    }

private:
    void visit(TreeNode* node, std::vector<int>& out) {
        if (node == nullptr) return;
        out.push_back(node->val);
        visit(node->left, out);
        visit(node->right, out);
    }
};
