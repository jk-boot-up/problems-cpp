#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MinimumSizeSubarraySum {
public:
    int minSubArrayLen(int target, const std::vector<int>& nums) {
        int left = 0, sum = 0, best = INT_MAX;
        for (int right = 0; right < std::ssize(nums); ++right) {
            sum += nums[right];
            while (sum >= target) {
                best = std::min(best, right - left + 1);
                sum -= nums[left++];
            }
        }
        return best == INT_MAX ? 0 : best;
    }
};
