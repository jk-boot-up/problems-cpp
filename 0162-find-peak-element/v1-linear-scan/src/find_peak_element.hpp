#pragma once

#include <iterator>
#include <vector>

class FindPeakElement {
public:
    int findPeakElement(const std::vector<int>& nums) {
        for (int i = 0; i + 1 < std::ssize(nums); ++i) {
            if (nums[i] > nums[i + 1]) return i;
        }
        return std::ssize(nums) - 1;
    }
};
