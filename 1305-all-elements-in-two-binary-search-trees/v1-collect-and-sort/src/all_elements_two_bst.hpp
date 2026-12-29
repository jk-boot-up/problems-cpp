#pragma once

#include <algorithm>
#include <vector>

#include "tree_node.hpp"

class AllElementsTwoBST {
public:
    std::vector<int> getAllElements(TreeNode* root1, TreeNode* root2) {
        std::vector<int> all;
        collect(root1, all);
        collect(root2, all);
        std::sort(all.begin(), all.end());
        return all;
    }

private:
    void collect(TreeNode* node, std::vector<int>& all) {
        if (node == nullptr) return;
        all.push_back(node->val);
        collect(node->left, all);
        collect(node->right, all);
    }
};
