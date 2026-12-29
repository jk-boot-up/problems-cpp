#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumBuildingHeight {
public:
    int maxBuilding(int n, const std::vector<std::vector<int>>& restrictions) {
        int r = std::ssize(restrictions) + 1;
        std::vector<std::vector<int>> limit(r);
        limit[0] = {1, 0};
        for (int i = 1; i < r; ++i) limit[i] = restrictions[i - 1];
        std::stable_sort(limit.begin(), limit.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        for (int i = 1; i < r; ++i)
            limit[i][1] = std::min(limit[i][1], limit[i - 1][1] + limit[i][0] - limit[i - 1][0]);
        int best = limit[r - 1][1] + n - limit[r - 1][0];
        for (int i = r - 2; i >= 0; --i) {
            int distance = limit[i + 1][0] - limit[i][0];
            limit[i][1] = std::min(limit[i][1], limit[i + 1][1] + distance);
            best = std::max(best, (limit[i][1] + limit[i + 1][1] + distance) / 2);
        }
        return best;
    }
};
