#pragma once

#include <algorithm>
#include <numeric>
#include <vector>

class SplitArrayLargestSum {
public:
    int splitArray(const std::vector<int>& nums, int k) {
        long long lo = 0, hi = 0;
        for (int v : nums) {
            lo = std::max<long long>(lo, v);
            hi += v;
        }
        while (lo < hi) {
            long long cap = std::midpoint(lo, hi);
            if (pieces(nums, cap) <= k) hi = cap;
            else lo = cap + 1;
        }
        return static_cast<int>(lo);
    }

private:
    int pieces(const std::vector<int>& nums, long long cap) {
        int count = 1;
        long long sum = 0;
        for (int v : nums) {
            if (sum + v > cap) {
                ++count;
                sum = 0;
            }
            sum += v;
        }
        return count;
    }
};
