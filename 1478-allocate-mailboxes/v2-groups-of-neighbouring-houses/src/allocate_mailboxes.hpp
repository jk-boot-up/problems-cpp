#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class AllocateMailboxes {
public:
    int minDistance(const std::vector<int>& houses, int k) {
        int n = std::ssize(houses);
        std::vector<int> h = houses;
        std::sort(h.begin(), h.end());
        std::vector<std::vector<int>> cost(n, std::vector<int>(n));
        for (int i = n - 2; i >= 0; --i)
            for (int j = i + 1; j < n; ++j) cost[i][j] = h[j] - h[i] + (i + 1 < j ? cost[i + 1][j - 1] : 0);
        std::vector<int> best(n + 1);
        for (int j = 1; j <= n; ++j) best[j] = cost[0][j - 1];
        for (int boxes = 2; boxes <= k; ++boxes)
            for (int j = n; j > 0; --j)
                for (int i = 0; i < j; ++i) best[j] = std::min(best[j], best[i] + cost[i][j - 1]);
        return best[n];
    }
};
