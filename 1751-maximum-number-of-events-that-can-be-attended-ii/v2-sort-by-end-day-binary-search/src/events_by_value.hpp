#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <utility>
#include <vector>

class EventsByValue {
public:
    int maxValue(const std::vector<std::vector<int>>& events, int k) {
        std::vector<std::vector<int>> e = events;
        std::stable_sort(e.begin(), e.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        int n = std::ssize(e);
        std::vector<int> earlier(n);
        std::vector<int> row(n + 1);
        for (int i = 0; i < n; ++i) {
            int lo = 0, hi = i;
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (e[mid][1] < e[i][0]) lo = mid + 1;
                else hi = mid;
            }
            earlier[i] = lo;
        }
        for (int j = 1; j <= k; ++j) {
            std::vector<int> next(n + 1);
            for (int i = 0; i < n; ++i) next[i + 1] = std::max(next[i], e[i][2] + row[earlier[i]]);
            row = std::move(next);
        }
        return row[n];
    }
};
