#pragma once

#include <optional>

#include "tree_node.hpp"

class ValidateBST {
    std::optional<int> prev;

public:
    bool isValidBST(TreeNode* root) {
        prev = std::nullopt;
        return inorder(root);
    }

private:
    bool inorder(TreeNode* n) {
        if (n == nullptr) return true;
        if (!inorder(n->left)) return false;
        if (prev.has_value() && n->val <= (*prev)) return false;
        prev = n->val;
        return inorder(n->right);
    }
};
