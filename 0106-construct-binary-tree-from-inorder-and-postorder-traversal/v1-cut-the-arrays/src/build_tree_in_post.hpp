#pragma once

#include <iterator>
#include <vector>

#include "tree_node.hpp"

class BuildTreeInPost {
public:
    TreeNode* buildTree(const std::vector<int>& inorder, const std::vector<int>& postorder) {
        int n = std::ssize(inorder);
        if (n == 0) return nullptr;
        TreeNode* root = new TreeNode(postorder[n - 1]);
        int i = 0;
        while (inorder[i] != root->val) ++i;
        root->left = buildTree(std::vector<int>(inorder.begin(), inorder.begin() + i),
                               std::vector<int>(postorder.begin(), postorder.begin() + i));
        root->right = buildTree(std::vector<int>(inorder.begin() + i + 1, inorder.begin() + n),
                                std::vector<int>(postorder.begin() + i, postorder.begin() + n - 1));
        return root;
    }
};
