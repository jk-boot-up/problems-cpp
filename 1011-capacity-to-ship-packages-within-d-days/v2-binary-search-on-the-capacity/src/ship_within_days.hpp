#pragma once

#include <algorithm>
#include <numeric>
#include <vector>

class ShipWithinDays {
public:
    int shipWithinDays(const std::vector<int>& weights, int days) {
        int lo = 0, hi = 0;
        for (int w : weights) {
            lo = std::max(lo, w);
            hi += w;
        }
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (daysNeeded(weights, mid) <= days) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

private:
    int daysNeeded(const std::vector<int>& weights, int capacity) {
        int days = 1, load = 0;
        for (int w : weights) {
            if (load + w > capacity) {
                ++days;
                load = 0;
            }
            load += w;
        }
        return days;
    }
};
