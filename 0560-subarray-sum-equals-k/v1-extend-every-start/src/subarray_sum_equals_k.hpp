#pragma once

#include <iterator>
#include <vector>

class SubarraySumEqualsK {
public:
    int subarraySum(const std::vector<int>& nums, int k) {
        int count = 0;
        for (int start = 0; start < std::ssize(nums); ++start) {
            int sum = 0;
            for (int end = start; end < std::ssize(nums); ++end) {
                sum += nums[end];
                if (sum == k) ++count;
            }
        }
        return count;
    }
};
