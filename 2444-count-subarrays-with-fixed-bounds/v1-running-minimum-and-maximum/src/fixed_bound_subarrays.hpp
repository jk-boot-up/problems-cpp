#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class FixedBoundSubarrays {
public:
    long long countSubarrays(const std::vector<int>& nums, int minK, int maxK) {
        long long total = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int min = nums[i], max = nums[i];
            for (int j = i; j < std::ssize(nums); ++j) {
                min = std::min(min, nums[j]);
                max = std::max(max, nums[j]);
                if (min < minK || max > maxK) break;
                if (min == minK && max == maxK) ++total;
            }
        }
        return total;
    }
};
