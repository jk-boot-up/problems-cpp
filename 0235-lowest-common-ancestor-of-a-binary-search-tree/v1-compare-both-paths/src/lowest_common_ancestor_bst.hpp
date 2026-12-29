#pragma once

#include <algorithm>
#include <vector>

#include "tree_node.hpp"

class LowestCommonAncestorBST {
public:
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
        std::vector<TreeNode*> a = path(root, p->val);
        std::vector<TreeNode*> b = path(root, q->val);
        int i = 0;
        while (i + 1 < std::min(static_cast<int>(a.size()), static_cast<int>(b.size())) && a[i + 1] == b[i + 1]) ++i;
        return a[i];
    }

private:
    std::vector<TreeNode*> path(TreeNode* node, int target) {
        std::vector<TreeNode*> path = {node};
        while (node->val != target) {
            node = target < node->val ? node->left : node->right;
            path.push_back(node);
        }
        return path;
    }
};
