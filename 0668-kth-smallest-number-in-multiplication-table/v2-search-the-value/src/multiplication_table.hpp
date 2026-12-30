#pragma once

#include <algorithm>
#include <numeric>

class MultiplicationTable {
public:
    int findKthNumber(int m, int n, int k) {
        int lo = 1, hi = m * n;
        while (lo < hi) {
            int v = std::midpoint(lo, hi), count = 0;
            for (int i = 1; i <= m; ++i) count += std::min(v / i, n);
            if (count >= k) hi = v;
            else lo = v + 1;
        }
        return lo;
    }
};
