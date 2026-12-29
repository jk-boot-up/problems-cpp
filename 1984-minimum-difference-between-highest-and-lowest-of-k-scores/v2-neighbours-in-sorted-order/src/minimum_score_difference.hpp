#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MinimumScoreDifference {
public:
    int minimumDifference(const std::vector<int>& nums, int k) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        int best = INT_MAX;
        for (int i = k - 1; i < std::ssize(sorted); ++i) best = std::min(best, sorted[i] - sorted[i - k + 1]);
        return best;
    }
};
