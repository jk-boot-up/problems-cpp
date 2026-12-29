#pragma once

#include <iterator>
#include <set>
#include <vector>

class SlidingWindowMedian {
public:
    std::vector<double> medianSlidingWindow(const std::vector<int>& nums, int k) {
        auto byValue = [&](int a, int b) { return nums[a] != nums[b] ? nums[a] < nums[b] : a < b; };
        std::set<int, decltype(byValue)> low(byValue), high(byValue);  // indices, so equal values stay distinct
        std::vector<double> medians(nums.size() - k + 1);
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (i >= k && low.erase(i - k) == 0) high.erase(i - k);
            low.insert(i);
            high.insert(*low.rbegin());
            low.erase(std::prev(low.end()));
            while (low.size() < high.size()) {
                low.insert(*high.begin());
                high.erase(high.begin());
            }
            if (i < k - 1) continue;
            double middle = nums[*low.rbegin()];
            medians[i - k + 1] = k % 2 == 1 ? middle : (middle + nums[*high.begin()]) / 2;
        }
        return medians;
    }
};
