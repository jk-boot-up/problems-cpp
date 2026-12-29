#pragma once

#include <vector>

#include "tree_node.hpp"

class MaximumBinaryTree {
public:
    TreeNode* constructMaximumBinaryTree(const std::vector<int>& nums) {
        return build(nums, 0, static_cast<int>(nums.size()));
    }

private:
    TreeNode* build(const std::vector<int>& nums, int from, int to) {
        if (from == to) return nullptr;
        int top = from;
        for (int i = from; i < to; ++i)
            if (nums[i] > nums[top]) top = i;
        TreeNode* node = new TreeNode(nums[top]);
        node->left = build(nums, from, top);
        node->right = build(nums, top + 1, to);
        return node;
    }
};
