#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SlidingWindowMedian {
public:
    std::vector<double> medianSlidingWindow(const std::vector<int>& nums, int k) {
        std::vector<int> window;  // always sorted
        std::vector<double> medians(nums.size() - k + 1);
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (i >= k) window.erase(std::lower_bound(window.begin(), window.end(), nums[i - k]));
            window.insert(std::lower_bound(window.begin(), window.end(), nums[i]), nums[i]);
            if (i >= k - 1) medians[i - k + 1] = (static_cast<double>(window[(k - 1) / 2]) + window[k / 2]) / 2;
        }
        return medians;
    }
};
