#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumWidthRamp {
public:
    int maxWidthRamp(const std::vector<int>& nums) {
        std::vector<int> order(nums.size());
        for (int i = 0; i < std::ssize(order); ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return nums[a] < nums[b]; });
        int best = 0, first = std::ssize(nums);
        for (int j : order) {
            best = std::max(best, j - first);
            first = std::min(first, j);
        }
        return best;
    }
};
