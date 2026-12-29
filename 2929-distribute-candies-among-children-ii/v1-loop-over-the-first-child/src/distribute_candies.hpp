#pragma once

#include <algorithm>

class DistributeCandies {
public:
    long long distributeCandies(int n, int limit) {
        long long total = 0;
        for (int first = 0; first <= std::min(n, limit); ++first) {
            int rest = n - first;
            total += std::max(0, std::min(rest, limit) - std::max(0, rest - limit) + 1);
        }
        return total;
    }
};
