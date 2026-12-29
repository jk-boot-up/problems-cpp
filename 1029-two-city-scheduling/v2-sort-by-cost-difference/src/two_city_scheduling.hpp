#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class TwoCityScheduling {
public:
    int twoCitySchedCost(const std::vector<std::vector<int>>& costs) {
        std::vector<std::vector<int>> c = costs;
        std::stable_sort(c.begin(), c.end(), [](const std::vector<int>& x, const std::vector<int>& y) {
            return (x[0] - x[1]) < (y[0] - y[1]);
        });
        int n = std::ssize(c) / 2, total = 0;
        for (int i = 0; i < std::ssize(c); ++i) total += i < n ? c[i][0] : c[i][1];
        return total;
    }
};
