#pragma once

#include <algorithm>
#include <functional>
#include <iterator>
#include <queue>
#include <vector>

class MaxEventsAttended {
public:
    int maxEvents(const std::vector<std::vector<int>>& events) {
        std::vector<std::vector<int>> e = events;
        std::stable_sort(e.begin(), e.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::priority_queue<int, std::vector<int>, std::greater<>> ends;
        int attended = 0, i = 0, day = 0;
        while (i < std::ssize(e) || !ends.empty()) {
            if (ends.empty()) day = std::max(day, e[i][0]);
            while (i < std::ssize(e) && e[i][0] <= day) ends.push(e[i++][1]);
            while (!ends.empty() && ends.top() < day) ends.pop();
            if (!ends.empty()) {
                ends.pop();
                ++attended;
                ++day;
            }
        }
        return attended;
    }
};
