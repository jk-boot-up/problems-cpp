#pragma once

#include <iterator>
#include <vector>

class ScoreBelowK {
public:
    long long countSubarrays(const std::vector<int>& nums, long long k) {
        long long sum = 0, total = 0;
        for (int left = 0, right = 0; right < std::ssize(nums); ++right) {
            sum += nums[right];
            while (sum * (right - left + 1) >= k) sum -= nums[left++];
            total += right - left + 1;
        }
        return total;
    }
};
