#pragma once

#include <algorithm>
#include <vector>

class MergeIntervals {
public:
    std::vector<std::vector<int>> merge(const std::vector<std::vector<int>>& intervals) {
        std::vector<std::vector<int>> merged;
        for (const std::vector<int>& interval : intervals) merged = insert(merged, interval[0], interval[1]);
        return merged;
    }

private:
    std::vector<std::vector<int>> insert(const std::vector<std::vector<int>>& list, int start, int end) {
        std::vector<std::vector<int>> before;
        std::vector<std::vector<int>> after;
        for (const std::vector<int>& other : list) {
            if (other[1] < start) before.push_back(other);
            else if (other[0] > end) after.push_back(other);
            else {
                start = std::min(start, other[0]);
                end = std::max(end, other[1]);
            }
        }
        before.push_back({start, end});
        before.insert(before.end(), after.begin(), after.end());
        return before;
    }
};
