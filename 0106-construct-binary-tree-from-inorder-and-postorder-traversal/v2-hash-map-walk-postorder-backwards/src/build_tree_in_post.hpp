#pragma once

#include <iterator>
#include <vector>

#include "my_hash_map.hpp"
#include "tree_node.hpp"

class BuildTreeInPost {
    int next = 0;
    MyHashMap<int, int> inorderIndex;

public:
    TreeNode* buildTree(const std::vector<int>& inorder, const std::vector<int>& postorder) {
        inorderIndex = {};
        for (int i = 0; i < std::ssize(inorder); ++i) inorderIndex[inorder[i]] = i;
        next = std::ssize(postorder) - 1;
        return build(postorder, 0, static_cast<int>(inorder.size()) - 1);
    }

private:
    TreeNode* build(const std::vector<int>& postorder, int lo, int hi) {
        if (lo > hi) return nullptr;
        TreeNode* root = new TreeNode(postorder[next--]);
        int m = inorderIndex.at(root->val);
        root->right = build(postorder, m + 1, hi);
        root->left = build(postorder, lo, m - 1);
        return root;
    }
};
