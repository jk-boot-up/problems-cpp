#pragma once

#include <vector>

#include "tree_node.hpp"

class LeafSimilarTrees {
public:
    bool leafSimilar(TreeNode* root1, TreeNode* root2) {
        std::vector<int> a;
        std::vector<int> b;
        leaves(root1, a);
        leaves(root2, b);
        return a == b;
    }

private:
    void leaves(TreeNode* n, std::vector<int>& out) {
        if (n == nullptr) return;
        if (n->left == nullptr && n->right == nullptr) out.push_back(n->val);
        leaves(n->left, out);
        leaves(n->right, out);
    }
};
