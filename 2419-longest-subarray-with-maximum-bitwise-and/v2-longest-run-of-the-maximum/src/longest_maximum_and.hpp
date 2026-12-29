#pragma once

#include <algorithm>
#include <vector>

class LongestMaximumAnd {
public:
    int longestSubarray(const std::vector<int>& nums) {
        int max = 0, run = 0, best = 0;
        for (int x : nums) {
            if (x > max) {
                max = x;
                run = best = 0;
            }
            run = x == max ? run + 1 : 0;
            best = std::max(best, run);
        }
        return best;
    }
};
