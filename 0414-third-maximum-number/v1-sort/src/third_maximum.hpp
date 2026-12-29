#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ThirdMaximum {
public:
    int thirdMax(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int n = std::ssize(nums), different = 1;
        for (int i = n - 2; i >= 0; --i)
            if (nums[i] != nums[i + 1] && ++different == 3) return nums[i];
        return nums[n - 1];
    }
};
