#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class KthSmallestPairDistance {
public:
    int smallestDistancePair(std::vector<int> nums, int k) {
        std::sort(nums.begin(), nums.end());
        int lo = 0, hi = nums.back() - nums[0];
        while (lo < hi) {
            int limit = std::midpoint(lo, hi), pairs = 0;
            for (int l = 0, r = 1; r < std::ssize(nums); ++r) {
                while (nums[r] - nums[l] > limit) ++l;
                pairs += r - l;
            }
            if (pairs >= k) hi = limit;
            else lo = limit + 1;
        }
        return lo;
    }
};
