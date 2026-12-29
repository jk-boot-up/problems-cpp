#pragma once

#include <iterator>
#include <vector>

class ContinuousSubarraySum {
public:
    bool checkSubarraySum(const std::vector<int>& nums, int k) {
        for (int start = 0; start < std::ssize(nums); ++start) {
            long long rest = nums[start] % k;
            for (int end = start + 1; end < std::ssize(nums); ++end) {
                rest = (rest + nums[end] % k) % k;
                if (rest == 0) return true;
            }
        }
        return false;
    }
};
