#pragma once

#include <iterator>
#include <vector>

#include "my_hash_map.hpp"
#include "tree_node.hpp"

class BuildTreePreIn {
    int next = 0;
    MyHashMap<int, int> inorderIndex;

public:
    TreeNode* buildTree(const std::vector<int>& preorder, const std::vector<int>& inorder) {
        inorderIndex = {};
        for (int i = 0; i < std::ssize(inorder); ++i) inorderIndex[inorder[i]] = i;
        next = 0;
        return build(preorder, 0, static_cast<int>(inorder.size()) - 1);
    }

private:
    TreeNode* build(const std::vector<int>& preorder, int lo, int hi) {
        if (lo > hi) return nullptr;
        TreeNode* root = new TreeNode(preorder[next++]);
        int m = inorderIndex.at(root->val);
        root->left = build(preorder, lo, m - 1);
        root->right = build(preorder, m + 1, hi);
        return root;
    }
};
