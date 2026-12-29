#pragma once

#include <algorithm>
#include <utility>
#include <vector>

class CountIntervals {
    std::vector<std::vector<int>> intervals;
    int count_ = 0;

public:
    void add(int left, int right) {
        std::vector<std::vector<int>> rest;
        int newLeft = left, newRight = right;
        for (const std::vector<int>& other : intervals) {
            if (other[1] < left || other[0] > right) {
                rest.push_back(other);
                continue;
            }
            newLeft = std::min(newLeft, other[0]);
            newRight = std::max(newRight, other[1]);
            count_ -= other[1] - other[0] + 1;
        }
        rest.push_back({newLeft, newRight});
        count_ += newRight - newLeft + 1;
        intervals = std::move(rest);
    }

    int count() { return count_; }
};
