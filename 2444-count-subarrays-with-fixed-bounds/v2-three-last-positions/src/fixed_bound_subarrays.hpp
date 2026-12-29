#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class FixedBoundSubarrays {
public:
    long long countSubarrays(const std::vector<int>& nums, int minK, int maxK) {
        long long total = 0;
        int lastMin = -1, lastMax = -1, lastBad = -1;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (nums[i] == minK) lastMin = i;
            if (nums[i] == maxK) lastMax = i;
            if (nums[i] < minK || nums[i] > maxK) lastBad = i;
            total += std::max(0, std::min(lastMin, lastMax) - lastBad);
        }
        return total;
    }
};
