#pragma once

#include <numeric>
#include <vector>

#include "tree_node.hpp"

class SortedArrayToBST {
public:
    TreeNode* sortedArrayToBST(const std::vector<int>& nums) {
        return build(nums, 0, static_cast<int>(nums.size()) - 1);
    }

private:
    TreeNode* build(const std::vector<int>& nums, int lo, int hi) {
        if (lo > hi) return nullptr;
        int mid = std::midpoint(lo, hi);
        return new TreeNode(nums[mid], build(nums, lo, mid - 1), build(nums, mid + 1, hi));
    }
};
