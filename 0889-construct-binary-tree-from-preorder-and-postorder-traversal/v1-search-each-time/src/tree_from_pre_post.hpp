#pragma once

#include <iterator>
#include <vector>

#include "tree_node.hpp"

class TreeFromPrePost {
public:
    TreeNode* constructFromPrePost(const std::vector<int>& preorder, const std::vector<int>& postorder) {
        int n = std::ssize(preorder);
        if (n == 0) return nullptr;
        TreeNode* root = new TreeNode(preorder[0]);
        if (n == 1) return root;
        int left = 1;
        while (postorder[left - 1] != preorder[1]) ++left;
        root->left = constructFromPrePost(std::vector<int>(preorder.begin() + 1, preorder.begin() + left + 1),
                                          std::vector<int>(postorder.begin(), postorder.begin() + left));
        root->right = constructFromPrePost(std::vector<int>(preorder.begin() + left + 1, preorder.begin() + n),
                                           std::vector<int>(postorder.begin() + left, postorder.begin() + n - 1));
        return root;
    }
};
