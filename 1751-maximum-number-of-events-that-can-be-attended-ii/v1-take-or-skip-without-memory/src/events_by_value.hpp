#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class EventsByValue {
public:
    int maxValue(const std::vector<std::vector<int>>& events, int k) {
        std::vector<std::vector<int>> e = events;
        std::stable_sort(e.begin(), e.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        return best(e, 0, 0, k);
    }

private:
    int best(const std::vector<std::vector<int>>& e, int i, int busyUntil, int k) {
        if (i == std::ssize(e) || k == 0) return 0;
        int skip = best(e, i + 1, busyUntil, k);
        if (e[i][0] <= busyUntil) return skip;
        return std::max(skip, e[i][2] + best(e, i + 1, e[i][1], k - 1));
    }
};
