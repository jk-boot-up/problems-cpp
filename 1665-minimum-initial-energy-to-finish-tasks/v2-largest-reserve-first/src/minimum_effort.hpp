#pragma once

#include <algorithm>
#include <vector>

class MinimumEffort {
public:
    int minimumEffort(const std::vector<std::vector<int>>& tasks) {
        std::vector<std::vector<int>> order = tasks;
        std::stable_sort(order.begin(), order.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] - a[1] < b[0] - b[1];
        });
        int initial = 0, energy = 0;
        for (const std::vector<int>& t : order) {
            if (energy < t[1]) {
                initial += t[1] - energy;
                energy = t[1];
            }
            energy -= t[0];
        }
        return initial;
    }
};
