#pragma once

#include <vector>

#include "tree_node.hpp"

class PreorderTraversal {
public:
    std::vector<int> preorderTraversal(TreeNode* root) {
        std::vector<int> out;
        TreeNode* node = root;
        while (node != nullptr) {
            if (node->left == nullptr) {
                out.push_back(node->val);
                node = node->right;
                continue;
            }
            TreeNode* last = node->left;
            while (last->right != nullptr && last->right != node) last = last->right;
            if (last->right == nullptr) {
                out.push_back(node->val);
                last->right = node;
                node = node->left;
            } else {
                last->right = nullptr;
                node = node->right;
            }
        }
        return out;
    }
};
