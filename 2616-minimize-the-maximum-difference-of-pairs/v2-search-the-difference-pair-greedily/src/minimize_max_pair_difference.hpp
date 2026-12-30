#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class MinimizeMaxPairDifference {
public:
    int minimizeMax(std::vector<int> nums, int p) {
        std::sort(nums.begin(), nums.end());
        int lo = 0, hi = nums.back() - nums[0];
        while (lo < hi) {
            int limit = std::midpoint(lo, hi), pairs = 0;
            for (int i = 1; i < std::ssize(nums); ++i) {
                if (nums[i] - nums[i - 1] > limit) continue;
                ++pairs;
                ++i;
            }
            if (pairs >= p) hi = limit;
            else lo = limit + 1;
        }
        return lo;
    }
};
