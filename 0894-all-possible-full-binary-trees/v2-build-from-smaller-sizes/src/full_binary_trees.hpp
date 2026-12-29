#pragma once

#include <utility>
#include <vector>

#include "tree_node.hpp"

class FullBinaryTrees {
public:
    std::vector<TreeNode*> allPossibleFBT(int n) {
        if (n % 2 == 0) return {};
        std::vector<std::vector<TreeNode*>> bySize;  // index k holds the size 2k + 1
        bySize.push_back({new TreeNode(0)});
        for (int k = 1; 2 * k + 1 <= n; ++k) {
            std::vector<TreeNode*> trees;
            for (int left = 0; left < k; ++left) {
                for (TreeNode* l : bySize[left]) {
                    for (TreeNode* r : bySize[k - 1 - left]) {
                        TreeNode* root = new TreeNode(0);
                        root->left = l;
                        root->right = r;
                        trees.push_back(root);
                    }
                }
            }
            bySize.push_back(std::move(trees));
        }
        return bySize.back();
    }
};
