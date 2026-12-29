#pragma once

#include <algorithm>
#include <vector>

class MinimumEffort {
public:
    int minimumEffort(const std::vector<std::vector<int>>& tasks) {
        std::vector<std::vector<int>> order = tasks;
        std::stable_sort(order.begin(), order.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[1] - a[0] < b[1] - b[0];
        });
        int need = 0;
        for (const std::vector<int>& t : order) need = std::max(t[1], need + t[0]);
        return need;
    }
};
