#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class BeautifulTowers {
public:
    long long maximumSumOfHeights(const std::vector<int>& maxHeights) {
        int n = std::ssize(maxHeights);
        long long best = 0;
        for (int peak = 0; peak < n; ++peak) {
            long long sum = maxHeights[peak];
            for (int i = peak - 1, h = maxHeights[peak]; i >= 0; --i) sum += h = std::min(h, maxHeights[i]);
            for (int i = peak + 1, h = maxHeights[peak]; i < n; ++i) sum += h = std::min(h, maxHeights[i]);
            best = std::max(best, sum);
        }
        return best;
    }
};
