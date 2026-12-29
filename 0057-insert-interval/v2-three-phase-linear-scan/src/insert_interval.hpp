#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class InsertInterval {
public:
    std::vector<std::vector<int>> insert(const std::vector<std::vector<int>>& intervals,
                                         const std::vector<int>& newInterval) {
        std::vector<std::vector<int>> out;
        int i = 0, n = std::ssize(intervals), start = newInterval[0], end = newInterval[1];
        while (i < n && intervals[i][1] < start) out.push_back(intervals[i++]);
        while (i < n && intervals[i][0] <= end) {
            start = std::min(start, intervals[i][0]);
            end = std::max(end, intervals[i][1]);
            ++i;
        }
        out.push_back({start, end});
        while (i < n) out.push_back(intervals[i++]);
        return out;
    }
};
