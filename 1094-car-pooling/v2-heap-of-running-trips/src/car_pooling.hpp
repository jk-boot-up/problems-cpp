#pragma once

#include <algorithm>
#include <queue>
#include <vector>

class CarPooling {
public:
    bool carPooling(const std::vector<std::vector<int>>& trips, int capacity) {
        std::vector<std::vector<int>> sorted = trips;
        std::stable_sort(sorted.begin(), sorted.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        auto runningOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[2] > b[2]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(runningOrder)> running(
            runningOrder);
        int passengers = 0;
        for (const std::vector<int>& trip : sorted) {
            while (!running.empty() && running.top()[2] <= trip[1]) {
                passengers -= running.top()[0];
                running.pop();
            }
            passengers += trip[0];
            if (passengers > capacity) return false;
            running.push(trip);
        }
        return true;
    }
};
