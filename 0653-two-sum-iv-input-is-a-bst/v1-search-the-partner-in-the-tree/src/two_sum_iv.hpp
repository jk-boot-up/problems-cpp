#pragma once

#include "tree_node.hpp"

class TwoSumIV {
public:
    bool findTarget(TreeNode* root, int k) { return visit(root, root, k); }

private:
    bool visit(TreeNode* node, TreeNode* root, int k) {
        if (node == nullptr) return false;
        int wanted = k - node->val;
        TreeNode* partner = root;
        while (partner != nullptr && partner->val != wanted)
            partner = wanted < partner->val ? partner->left : partner->right;
        return (partner != nullptr && partner != node) || visit(node->left, root, k) || visit(node->right, root, k);
    }
};
