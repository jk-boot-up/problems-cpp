#pragma once

#include <algorithm>
#include <vector>

class MergeIntervals {
public:
    std::vector<std::vector<int>> merge(const std::vector<std::vector<int>>& intervals) {
        std::vector<std::vector<int>> sorted = intervals;
        std::stable_sort(sorted.begin(), sorted.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::vector<std::vector<int>> out;
        for (const std::vector<int>& cur : sorted) {
            if (!out.empty() && cur[0] <= out.back()[1]) {
                out.back()[1] = std::max(out.back()[1], cur[1]);
            } else {
                out.push_back({cur[0], cur[1]});
            }
        }
        return out;
    }
};
