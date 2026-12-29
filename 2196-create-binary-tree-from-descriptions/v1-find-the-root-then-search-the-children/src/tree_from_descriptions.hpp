#pragma once

#include <vector>

#include "tree_node.hpp"

class TreeFromDescriptions {
public:
    TreeNode* createBinaryTree(const std::vector<std::vector<int>>& descriptions) {
        int root = descriptions[0][0];
        for (bool moved = true; moved;) {
            // go up to the root
            moved = false;
            for (const std::vector<int>& d : descriptions) {
                if (d[1] == root) {
                    root = d[0];
                    moved = true;
                }
            }
        }
        return build(descriptions, root);
    }

private:
    TreeNode* build(const std::vector<std::vector<int>>& descriptions, int value) {
        TreeNode* node = new TreeNode(value);
        for (const std::vector<int>& d : descriptions) {
            if (d[0] != value) continue;
            if (d[2] == 1) node->left = build(descriptions, d[1]);
            else node->right = build(descriptions, d[1]);
        }
        return node;
    }
};
