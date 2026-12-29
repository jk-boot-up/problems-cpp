#pragma once

#include <iterator>
#include <vector>

#include "tree_node.hpp"

class BstFromPreorder {
public:
    TreeNode* bstFromPreorder(const std::vector<int>& preorder) {
        TreeNode* root = new TreeNode(preorder[0]);
        for (int i = 1; i < std::ssize(preorder); ++i) {
            TreeNode* at = root;
            TreeNode* node = new TreeNode(preorder[i]);
            while (true) {
                if (node->val < at->val) {
                    if (at->left == nullptr) {
                        at->left = node;
                        break;
                    }
                    at = at->left;
                } else {
                    if (at->right == nullptr) {
                        at->right = node;
                        break;
                    }
                    at = at->right;
                }
            }
        }
        return root;
    }
};
