#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SumOfSubarrayRanges {
public:
    long long subArrayRanges(const std::vector<int>& nums) {
        long long sum = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int min = nums[i], max = nums[i];
            for (int j = i + 1; j < std::ssize(nums); ++j) {
                min = std::min(min, nums[j]);
                max = std::max(max, nums[j]);
                sum += static_cast<long long>(max) - min;
            }
        }
        return sum;
    }
};
