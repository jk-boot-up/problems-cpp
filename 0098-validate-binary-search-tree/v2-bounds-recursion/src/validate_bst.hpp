#pragma once

#include <climits>

#include "tree_node.hpp"

class ValidateBST {
public:
    bool isValidBST(TreeNode* root) { return valid(root, LLONG_MIN, LLONG_MAX); }

private:
    bool valid(TreeNode* n, long long low, long long high) {
        if (n == nullptr) return true;
        if (n->val <= low || n->val >= high) return false;
        return valid(n->left, low, n->val) && valid(n->right, n->val, high);
    }
};
