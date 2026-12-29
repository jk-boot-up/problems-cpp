#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ShortestSubarrayAtLeastK {
public:
    int shortestSubarray(const std::vector<int>& nums, int k) {
        int best = std::ssize(nums) + 1;
        for (int i = 0; i < std::ssize(nums); ++i) {
            long long sum = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                sum += nums[j];
                if (sum < k) continue;
                best = std::min(best, j - i + 1);
                break;
            }
        }
        return best > std::ssize(nums) ? -1 : best;
    }
};
