#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class ShortestUnsortedSubarray {
public:
    int findUnsortedSubarray(const std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        int lo = 0, hi = std::ssize(nums) - 1;
        while (lo <= hi && nums[lo] == sorted[lo]) ++lo;
        while (hi >= lo && nums[hi] == sorted[hi]) --hi;
        return hi - lo + 1;
    }
};
