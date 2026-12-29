#pragma once

#include <algorithm>
#include <vector>

class InsertInterval {
public:
    std::vector<std::vector<int>> insert(std::vector<std::vector<int>> intervals, const std::vector<int>& newInterval) {
        intervals.push_back(newInterval);
        std::sort(intervals.begin(), intervals.end());
        std::vector<std::vector<int>> out;
        for (const std::vector<int>& x : intervals) {
            if (!out.empty() && out.back()[1] >= x[0]) out.back()[1] = std::max(out.back()[1], x[1]);
            else out.push_back(x);
        }
        return out;
    }
};
