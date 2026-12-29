#pragma once

#include <climits>
#include <vector>

class MinimumScoreDifference {
public:
    int minimumDifference(const std::vector<int>& nums, int k) {
        int best = INT_MAX;
        for (int low : nums) {
            for (int high : nums) {
                if (high < low || high - low >= best) continue;
                int inside = 0;
                for (int x : nums)
                    if (low <= x && x <= high) ++inside;
                if (inside >= k) best = high - low;
            }
        }
        return best;
    }
};
