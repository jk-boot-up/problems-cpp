#pragma once

#include <iterator>
#include <vector>

class SearchInsertPosition {
public:
    int searchInsert(const std::vector<int>& nums, int target) {
        for (int i = 0; i < std::ssize(nums); ++i)
            if (nums[i] >= target) return i;
        return std::ssize(nums);
    }
};
