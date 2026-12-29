#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaxEventsAttended {
    std::vector<int> next;

public:
    int maxEvents(const std::vector<std::vector<int>>& events) {
        std::vector<std::vector<int>> e = events;
        std::stable_sort(e.begin(), e.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        next = std::vector<int>(e.back()[1] + 2);
        for (int d = 0; d < std::ssize(next); ++d) next[d] = d;
        int attended = 0;
        for (const std::vector<int>& x : e) {
            int day = find(x[0]);
            if (day <= x[1]) {
                ++attended;
                next[day] = day + 1;
            }
        }
        return attended;
    }

private:
    int find(int d) {
        while (next[d] != d) d = next[d] = next[next[d]];
        return d;
    }
};
