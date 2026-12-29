#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class IntervalIntersections {
public:
    std::vector<std::vector<int>> intervalIntersection(const std::vector<std::vector<int>>& firstList,
                                                       const std::vector<std::vector<int>>& secondList) {
        std::vector<std::vector<int>> out;
        for (int i = 0, j = 0; i < std::ssize(firstList) && j < std::ssize(secondList);) {
            int start = std::max(firstList[i][0], secondList[j][0]), end = std::min(firstList[i][1], secondList[j][1]);
            if (start <= end) out.push_back({start, end});
            if (firstList[i][1] < secondList[j][1]) ++i;
            else ++j;
        }
        return out;
    }
};
