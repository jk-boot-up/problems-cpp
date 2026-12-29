#pragma once

#include <algorithm>
#include <vector>

class IntervalIntersections {
public:
    std::vector<std::vector<int>> intervalIntersection(const std::vector<std::vector<int>>& firstList,
                                                       const std::vector<std::vector<int>>& secondList) {
        std::vector<std::vector<int>> out;
        for (const std::vector<int>& a : firstList) {
            for (const std::vector<int>& b : secondList) {
                int start = std::max(a[0], b[0]), end = std::min(a[1], b[1]);
                if (start <= end) out.push_back({start, end});
            }
        }
        return out;
    }
};
