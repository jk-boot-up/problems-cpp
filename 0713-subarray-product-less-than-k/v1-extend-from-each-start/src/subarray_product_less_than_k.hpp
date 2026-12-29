#pragma once

#include <iterator>
#include <vector>

class SubarrayProductLessThanK {
public:
    int numSubarrayProductLessThanK(const std::vector<int>& nums, int k) {
        int count = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            long long product = 1;
            for (int end = start; end < std::ssize(nums); ++end) {
                product *= nums[end];
                if (product >= k) break;
                ++count;
            }
        }
        return count;
    }
};
