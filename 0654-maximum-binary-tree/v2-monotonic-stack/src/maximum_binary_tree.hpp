#pragma once

#include <deque>
#include <vector>

#include "tree_node.hpp"

class MaximumBinaryTree {
public:
    TreeNode* constructMaximumBinaryTree(const std::vector<int>& nums) {
        std::deque<TreeNode*> stack;
        for (int x : nums) {
            TreeNode* node = new TreeNode(x);
            while (!stack.empty() && stack.front()->val < x) {
                node->left = stack.front();
                stack.pop_front();
            }
            if (!stack.empty()) stack.front()->right = node;
            stack.push_front(node);
        }
        return stack.back();
    }
};
