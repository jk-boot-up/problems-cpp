#pragma once

#include <algorithm>

class BoundedArrayMaximum {
public:
    int maxValue(int n, int index, int maxSum) {
        int lo = 1, hi = maxSum;
        while (lo < hi) {
            int v = hi - (hi - lo) / 2;
            if (v + side(v, index) + side(v, n - 1 - index) <= maxSum) lo = v;
            else hi = v - 1;
        }
        return lo;
    }

private:
    long long side(long long peak, long long length) {
        long long falling = std::min(peak - 1, length);
        return falling * (peak - 1 + peak - falling) / 2 + (length - falling);
    }
};
