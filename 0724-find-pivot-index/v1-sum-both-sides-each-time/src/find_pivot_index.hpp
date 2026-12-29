#pragma once

#include <iterator>
#include <vector>

class FindPivotIndex {
public:
    int pivotIndex(const std::vector<int>& nums) {
        for (int i = 0; i < std::ssize(nums); ++i) {
            int left = 0, right = 0;
            for (int j = 0; j < i; ++j) left += nums[j];
            for (int j = i + 1; j < std::ssize(nums); ++j) right += nums[j];
            if (left == right) return i;
        }
        return -1;
    }
};
