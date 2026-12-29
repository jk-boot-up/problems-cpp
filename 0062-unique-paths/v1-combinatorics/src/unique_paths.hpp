#pragma once

#include <algorithm>

class UniquePaths {
public:
    int uniquePaths(int m, int n) {
        long long result = 1;
        int k = std::min(m, n) - 1, total = m + n - 2;
        for (int i = 1; i <= k; ++i) {
            result = result * (total - k + i) / i;
        }
        return static_cast<int>(result);
    }
};
