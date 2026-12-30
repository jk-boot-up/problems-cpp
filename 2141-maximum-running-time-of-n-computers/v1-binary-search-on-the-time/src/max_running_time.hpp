#pragma once

#include <algorithm>
#include <vector>

class MaxRunningTime {
public:
    long long maxRunTime(int n, const std::vector<int>& batteries) {
        long long lo = 0, hi = 0;
        for (int b : batteries) hi += b;
        hi /= n;
        while (lo < hi) {
            long long mid = lo + (hi - lo + 1) / 2, usable = 0;
            for (int b : batteries) usable += std::min<long long>(b, mid);
            if (usable >= n * mid) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
};
