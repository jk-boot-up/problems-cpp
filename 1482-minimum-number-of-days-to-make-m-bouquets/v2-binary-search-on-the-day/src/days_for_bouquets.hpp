#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <numeric>
#include <vector>

class DaysForBouquets {
public:
    int minDays(const std::vector<int>& bloomDay, int m, int k) {
        if (static_cast<long long>(m) * k > std::ssize(bloomDay)) return -1;
        int lo = INT_MAX, hi = 0;
        for (int d : bloomDay) {
            lo = std::min(lo, d);
            hi = std::max(hi, d);
        }
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (bouquets(bloomDay, mid, k) >= m) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

private:
    int bouquets(const std::vector<int>& bloomDay, int day, int k) {
        int made = 0, row = 0;
        for (int d : bloomDay) {
            row = d <= day ? row + 1 : 0;
            if (row == k) {
                ++made;
                row = 0;
            }
        }
        return made;
    }
};
