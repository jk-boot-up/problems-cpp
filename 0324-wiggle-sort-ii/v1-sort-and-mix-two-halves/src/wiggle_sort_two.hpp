#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class WiggleSortTwo {
public:
    void wiggleSort(std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        int low = (std::ssize(nums) - 1) / 2, high = std::ssize(nums) - 1;
        for (int i = 0; i < std::ssize(nums); ++i) nums[i] = i % 2 == 0 ? sorted[low--] : sorted[high--];
    }
};
