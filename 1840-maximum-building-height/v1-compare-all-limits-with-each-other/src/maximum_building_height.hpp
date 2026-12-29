#pragma once

#include <algorithm>
#include <cstdlib>
#include <vector>

class MaximumBuildingHeight {
public:
    int maxBuilding(int n, const std::vector<std::vector<int>>& restrictions) {
        std::vector<std::vector<int>> limits = restrictions;
        limits.push_back({1, 0});
        std::stable_sort(limits.begin(), limits.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        int best = 0, lastId = 1, lastHeight = 0;
        for (const std::vector<int>& a : limits) {
            int height = a[1];
            for (const std::vector<int>& b : limits) height = std::min(height, b[1] + std::abs(a[0] - b[0]));
            best = std::max(best, (height + lastHeight + a[0] - lastId) / 2);
            lastId = a[0];
            lastHeight = height;
        }
        return std::max(best, lastHeight + n - lastId);
    }
};
