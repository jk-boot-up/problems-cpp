#pragma once

#include <utility>
#include <vector>

#include "tree_node.hpp"

class UniqueBSTsII {
public:
    std::vector<TreeNode*> generateTrees(int n) {
        std::vector<TreeNode*> trees;
        trees.push_back(nullptr);
        for (int x = 1; x <= n; ++x) {
            std::vector<TreeNode*> larger;
            for (TreeNode* tree : trees) {
                int places = 1;
                for (TreeNode* node = tree; node != nullptr; node = node->right) ++places;
                for (int depth = 0; depth < places; ++depth) larger.push_back(insert(tree, depth, x));
            }
            trees = std::move(larger);
        }
        return trees;
    }

private:
    TreeNode* insert(TreeNode* tree, int depth, int x) {
        TreeNode* node = new TreeNode(depth == 0 ? x : tree->val);
        node->left = depth == 0 ? tree : tree->left;
        if (depth > 0) node->right = insert(tree->right, depth - 1, x);
        return node;
    }
};
