#pragma once

#include <algorithm>
#include <climits>
#include <vector>

class MaximumGap {
public:
    int maximumGap(const std::vector<int>& nums) {
        int min = INT_MAX, max = 0;
        for (int x : nums) {
            min = std::min(min, x);
            max = std::max(max, x);
        }
        if (min == max) return 0;
        int width = std::max(1, (max - min) / (static_cast<int>(nums.size()) - 1)), buckets = (max - min) / width + 1;
        std::vector<int> low(buckets);
        std::vector<int> high(buckets);
        std::fill(low.begin(), low.end(), -1);
        for (int x : nums) {
            int b = (x - min) / width;
            low[b] = low[b] < 0 ? x : std::min(low[b], x);
            high[b] = std::max(high[b], x);
        }
        int gap = 0, last = min;
        for (int b = 0; b < buckets; ++b) {
            if (low[b] < 0) continue;
            gap = std::max(gap, low[b] - last);
            last = high[b];
        }
        return gap;
    }
};
