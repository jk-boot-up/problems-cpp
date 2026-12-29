#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class IntersectionSizeTwo {
public:
    int intersectionSizeTwo(const std::vector<std::vector<int>>& intervals) {
        std::vector<std::vector<int>> sorted = intervals;
        std::stable_sort(sorted.begin(), sorted.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? b[0] < a[0] : a[1] < b[1];
        });
        std::vector<int> needed(sorted.size(), 2);
        int size = 0;
        for (int i = 0; i < std::ssize(sorted); ++i) {
            int amount = needed[i];
            size += amount;
            for (int point = sorted[i][0]; point < sorted[i][0] + amount; ++point)
                for (int j = i; j < std::ssize(sorted); ++j)
                    if (needed[j] > 0 && point <= sorted[j][1]) --needed[j];
        }
        return size;
    }
};
