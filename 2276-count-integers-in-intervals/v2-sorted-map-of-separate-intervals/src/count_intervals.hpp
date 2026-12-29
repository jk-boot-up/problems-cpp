#pragma once

#include <algorithm>
#include <iterator>
#include <map>

class CountIntervals {
    std::map<int, int> intervals;  // left -> right, without overlaps
    int covered = 0;

public:
    void add(int left, int right) {
        auto next = intervals.upper_bound(right);
        while (next != intervals.begin()) {
            auto other = std::prev(next);  // the last interval that starts at or before right
            if (other->second < left) break;
            left = std::min(left, other->first);
            right = std::max(right, other->second);
            covered -= other->second - other->first + 1;
            next = intervals.erase(other);
        }
        intervals[left] = right;
        covered += right - left + 1;
    }

    int count() { return covered; }
};
