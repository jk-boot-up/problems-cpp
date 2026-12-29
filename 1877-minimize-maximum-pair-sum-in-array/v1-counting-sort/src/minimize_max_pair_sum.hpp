#pragma once

#include <algorithm>
#include <vector>

class MinimizeMaxPairSum {
public:
    int minPairSum(const std::vector<int>& nums) {
        int max = 0, worst = 0;
        for (int x : nums) max = std::max(max, x);
        std::vector<int> count(max + 1);
        for (int x : nums) ++count[x];
        for (int lo = 0, hi = max; lo <= hi;) {
            if (count[lo] == 0) ++lo;
            else if (count[hi] == 0) --hi;
            else {
                worst = std::max(worst, lo + hi);
                int pairs = lo == hi ? count[lo] : std::min(count[lo], count[hi]);
                count[lo] -= pairs;
                if (lo != hi) count[hi] -= pairs;
            }
        }
        return worst;
    }
};
