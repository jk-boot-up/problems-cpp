#pragma once

#include "tree_node.hpp"

class BottomLeftValue {
    int deepest = 0;
    int value = 0;

public:
    int findBottomLeftValue(TreeNode* root) {
        deepest = 0;
        visit(root, 1);
        return value;
    }

private:
    void visit(TreeNode* node, int depth) {
        if (node == nullptr) return;
        if (depth > deepest) {
            deepest = depth;
            value = node->val;
        }
        visit(node->left, depth + 1);
        visit(node->right, depth + 1);
    }
};
