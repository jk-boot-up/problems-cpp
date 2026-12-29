#pragma once

#include <algorithm>
#include <vector>

class TwoBestEvents {
public:
    int maxTwoEvents(const std::vector<std::vector<int>>& events) {
        std::vector<std::vector<int>> byStart = events;
        std::vector<std::vector<int>> byEnd = events;
        std::stable_sort(byStart.begin(), byStart.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::stable_sort(byEnd.begin(), byEnd.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        int best = 0, finished = 0, next = 0;
        for (const std::vector<int>& e : byStart) {
            while (byEnd[next][1] < e[0]) finished = std::max(finished, byEnd[next++][2]);
            best = std::max(best, finished + e[2]);
        }
        return best;
    }
};
