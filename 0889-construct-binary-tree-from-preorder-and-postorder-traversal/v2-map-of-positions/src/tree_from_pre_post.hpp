#pragma once

#include <iterator>
#include <vector>

#include "tree_node.hpp"

class TreeFromPrePost {
    std::vector<int> preorder;
    std::vector<int> place;

public:
    TreeNode* constructFromPrePost(const std::vector<int>& preorder, const std::vector<int>& postorder) {
        this->preorder = preorder;
        place = std::vector<int>(preorder.size() + 1);
        for (int i = 0; i < std::ssize(postorder); ++i) place[postorder[i]] = i;
        return build(0, 0, static_cast<int>(preorder.size()));
    }

private:
    TreeNode* build(int pre, int post, int size) {
        if (size == 0) return nullptr;
        TreeNode* root = new TreeNode(preorder[pre]);
        if (size == 1) return root;
        int left = place[preorder[pre + 1]] - post + 1;
        root->left = build(pre + 1, post, left);
        root->right = build(pre + 1 + left, post + left, size - 1 - left);
        return root;
    }
};
