#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "tree_node.hpp"

class RecoverBST {
public:
    void recoverTree(TreeNode* root) {
        std::vector<TreeNode*> nodes;
        collect(root, nodes);
        std::vector<int> values;
        for (TreeNode* node : nodes) values.push_back(node->val);
        std::sort(values.begin(), values.end());
        for (int i = 0; i < std::ssize(values); ++i) nodes[i]->val = values[i];
    }

private:
    void collect(TreeNode* node, std::vector<TreeNode*>& nodes) {
        if (node == nullptr) return;
        collect(node->left, nodes);
        nodes.push_back(node);
        collect(node->right, nodes);
    }
};
