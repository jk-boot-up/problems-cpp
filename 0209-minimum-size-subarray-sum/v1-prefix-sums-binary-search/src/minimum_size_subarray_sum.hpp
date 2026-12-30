#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <numeric>
#include <vector>

class MinimumSizeSubarraySum {
public:
    int minSubArrayLen(int target, const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> pre(n + 1);
        for (int i = 0; i < n; ++i) pre[i + 1] = pre[i] + nums[i];
        int best = INT_MAX;
        for (int i = 0; i < n; ++i) {
            int lo = i + 1, hi = n;
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (pre[mid] - pre[i] >= target) hi = mid;
                else lo = mid + 1;
            }
            if (pre[lo] - pre[i] >= target) best = std::min(best, lo - i);
        }
        return best == INT_MAX ? 0 : best;
    }
};
