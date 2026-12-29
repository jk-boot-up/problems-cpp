#pragma once

#include <vector>

#include "tree_node.hpp"

class KthSmallestBST {
public:
    int kthSmallest(TreeNode* root, int k) {
        std::vector<int> values;
        inorder(root, values);
        return values[k - 1];
    }

private:
    void inorder(TreeNode* n, std::vector<int>& out) {
        if (n == nullptr) return;
        inorder(n->left, out);
        out.push_back(n->val);
        inorder(n->right, out);
    }
};
