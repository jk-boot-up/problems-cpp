#pragma once

#include <algorithm>
#include <vector>

class MinTapsToWaterGarden {
public:
    int minTaps(int n, const std::vector<int>& ranges) {
        std::vector<int> reach(n + 1);
        for (int i = 0; i <= n; ++i) {
            int l = std::max(0, i - ranges[i]);
            reach[l] = std::max(reach[l], std::min(n, i + ranges[i]));
        }
        int taps = 0, end = 0, farthest = 0;
        for (int i = 0; i < n; ++i) {
            farthest = std::max(farthest, reach[i]);
            if (i == end) {
                if (farthest <= i) return -1;
                ++taps;
                end = farthest;
            }
        }
        return taps;
    }
};
