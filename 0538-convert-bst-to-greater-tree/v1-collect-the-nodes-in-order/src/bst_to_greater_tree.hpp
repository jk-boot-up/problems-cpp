#pragma once

#include <iterator>
#include <vector>

#include "tree_node.hpp"

class BSTToGreaterTree {
public:
    TreeNode* convertBST(TreeNode* root) {
        std::vector<TreeNode*> nodes;
        collect(root, nodes);
        for (int i = std::ssize(nodes) - 2; i >= 0; --i) nodes[i]->val += nodes[i + 1]->val;
        return root;
    }

private:
    void collect(TreeNode* node, std::vector<TreeNode*>& nodes) {
        if (node == nullptr) return;
        collect(node->left, nodes);
        nodes.push_back(node);
        collect(node->right, nodes);
    }
};
