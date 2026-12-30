#pragma once

#include <functional>
#include <numeric>
#include <utility>

class FirstBadVersion {
    std::function<bool(int)> isBadVersion;

public:
    explicit FirstBadVersion(std::function<bool(int)> isBadVersion) : isBadVersion(std::move(isBadVersion)) {}

    int firstBadVersion(int n) {
        int lo = 1, hi = n;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (isBadVersion(mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
