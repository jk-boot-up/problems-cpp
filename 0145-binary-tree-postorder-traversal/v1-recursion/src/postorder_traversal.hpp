#pragma once

#include <vector>

#include "tree_node.hpp"

class PostorderTraversal {
public:
    std::vector<int> postorderTraversal(TreeNode* root) {
        std::vector<int> out;
        visit(root, out);
        return out;
    }

private:
    void visit(TreeNode* node, std::vector<int>& out) {
        if (node == nullptr) return;
        visit(node->left, out);
        visit(node->right, out);
        out.push_back(node->val);
    }
};
