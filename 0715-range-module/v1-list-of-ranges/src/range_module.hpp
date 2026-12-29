#pragma once

#include <algorithm>
#include <utility>
#include <vector>

class RangeModule {
    std::vector<std::vector<int>> ranges;

public:
    void addRange(int left, int right) {
        std::vector<std::vector<int>> next;
        for (const std::vector<int>& r : ranges) {
            if (r[1] < left || r[0] > right) next.push_back(r);
            else {
                left = std::min(left, r[0]);
                right = std::max(right, r[1]);
            }
        }
        next.push_back({left, right});
        ranges = std::move(next);
    }

    bool queryRange(int left, int right) {
        for (const std::vector<int>& r : ranges)
            if (r[0] <= left && right <= r[1]) return true;
        return false;
    }

    void removeRange(int left, int right) {
        std::vector<std::vector<int>> next;
        for (const std::vector<int>& r : ranges) {
            if (r[0] < std::min(r[1], left)) next.push_back({r[0], std::min(r[1], left)});
            if (std::max(r[0], right) < r[1]) next.push_back({std::max(r[0], right), r[1]});
        }
        ranges = std::move(next);
    }
};
