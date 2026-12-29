#pragma once

#include <stack>
#include <vector>

#include "tree_node.hpp"

class PathSum {
public:
    bool hasPathSum(TreeNode* root, int targetSum) {
        if (root == nullptr) return false;
        std::stack<TreeNode*> nodes;
        nodes.push(root);
        std::stack<int> sums;
        sums.push(root->val);
        while (!nodes.empty()) {
            TreeNode* node = nodes.top();
            nodes.pop();
            int sum = sums.top();
            sums.pop();
            if (node->left == nullptr && node->right == nullptr && sum == targetSum) return true;
            for (TreeNode* child : std::vector<TreeNode*>{node->right, node->left}) {
                if (child == nullptr) continue;
                nodes.push(child);
                sums.push(sum + child->val);
            }
        }
        return false;
    }
};
