#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumProductSubarray {
public:
    int maxProduct(const std::vector<int>& nums) {
        int hi = nums[0], lo = nums[0], best = nums[0];
        for (int i = 1; i < std::ssize(nums); ++i) {
            int x = nums[i];
            if (x < 0) {
                int t = hi;
                hi = lo;
                lo = t;
            }
            hi = std::max(x, hi * x);
            lo = std::min(x, lo * x);
            best = std::max(best, hi);
        }
        return best;
    }
};
