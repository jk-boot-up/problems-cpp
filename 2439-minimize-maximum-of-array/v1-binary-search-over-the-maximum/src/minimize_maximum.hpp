#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class MinimizeMaximum {
public:
    int minimizeArrayValue(const std::vector<int>& nums) {
        int lo = 0, hi = 0;
        for (int x : nums) hi = std::max(hi, x);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (possible(nums, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

private:
    bool possible(const std::vector<int>& nums, int limit) {
        long long excess = 0;
        for (int i = std::ssize(nums) - 1; i > 0; --i) excess = std::max<long long>(0, excess + nums[i] - limit);
        return excess + nums[0] <= limit;
    }
};
