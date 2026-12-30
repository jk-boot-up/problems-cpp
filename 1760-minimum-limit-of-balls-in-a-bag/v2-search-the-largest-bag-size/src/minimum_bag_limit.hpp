#pragma once

#include <algorithm>
#include <numeric>
#include <vector>

class MinimumBagLimit {
public:
    int minimumSize(const std::vector<int>& nums, int maxOperations) {
        int lo = 1, hi = 1;
        for (int x : nums) hi = std::max(hi, x);
        while (lo < hi) {
            int limit = std::midpoint(lo, hi);
            long long operations = 0;
            for (int x : nums) operations += (x - 1) / limit;
            if (operations <= maxOperations) hi = limit;
            else lo = limit + 1;
        }
        return lo;
    }
};
