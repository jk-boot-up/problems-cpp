#pragma once

#include <iterator>
#include <vector>

class SubarrayProductLessThanK {
public:
    int numSubarrayProductLessThanK(const std::vector<int>& nums, int k) {
        if (k <= 1) return 0;
        long long product = 1;
        int count = 0, left = 0;
        for (int right = 0; right < std::ssize(nums); ++right) {
            product *= nums[right];
            while (product >= k) product /= nums[left++];
            count += right - left + 1;
        }
        return count;
    }
};
