#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ValidTriangleNumber {
public:
    int triangleNumber(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int total = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = i + 1; j < std::ssize(nums); ++j)
                for (int k = j + 1; k < std::ssize(nums); ++k)
                    if (nums[i] + nums[j] > nums[k]) ++total;
        return total;
    }
};
