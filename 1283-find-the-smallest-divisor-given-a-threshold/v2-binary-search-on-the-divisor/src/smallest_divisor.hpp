#pragma once

#include <algorithm>
#include <numeric>
#include <vector>

class SmallestDivisor {
public:
    int smallestDivisor(const std::vector<int>& nums, int threshold) {
        int lo = 1, hi = 1;
        for (int v : nums) hi = std::max(hi, v);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            long long sum = 0;
            for (int v : nums) sum += (v + mid - 1) / mid;
            if (sum <= threshold) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
