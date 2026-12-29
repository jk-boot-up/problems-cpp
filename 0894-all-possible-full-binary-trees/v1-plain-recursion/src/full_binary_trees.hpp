#pragma once

#include <vector>

#include "tree_node.hpp"

class FullBinaryTrees {
public:
    std::vector<TreeNode*> allPossibleFBT(int n) {
        if (n == 1) return {new TreeNode(0)};
        std::vector<TreeNode*> trees;
        for (int left = 1; left < n - 1 && n % 2 == 1; left += 2) {
            std::vector<TreeNode*> rights = allPossibleFBT(n - 1 - left);
            for (TreeNode* l : allPossibleFBT(left)) {
                for (TreeNode* r : rights) {
                    TreeNode* root = new TreeNode(0);
                    root->left = l;
                    root->right = r;
                    trees.push_back(root);
                }
            }
        }
        return trees;
    }
};
