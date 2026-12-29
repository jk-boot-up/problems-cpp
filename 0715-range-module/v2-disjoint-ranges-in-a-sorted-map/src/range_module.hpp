#pragma once

#include <algorithm>
#include <iterator>
#include <map>

class RangeModule {
    std::map<int, int> ranges;  // left -> right

public:
    void addRange(int left, int right) {
        auto a = floor(left), b = floor(right);
        if (b != ranges.end()) right = std::max(right, b->second);
        if (a != ranges.end() && a->second >= left) left = a->first;
        ranges.erase(ranges.lower_bound(left), ranges.upper_bound(right));
        ranges[left] = right;
    }

    bool queryRange(int left, int right) {
        auto a = floor(left);
        return a != ranges.end() && a->second >= right;
    }

    void removeRange(int left, int right) {
        auto a = floor(left - 1), b = floor(right - 1);  // the last ranges that start before left and before right
        if (b != ranges.end() && b->second > right) ranges[right] = b->second;
        if (a != ranges.end() && a->second > left) a->second = left;
        ranges.erase(ranges.lower_bound(left), ranges.lower_bound(right));
    }

private:
    /** The last range that starts at or before x, or end(). */
    std::map<int, int>::iterator floor(int x) {
        auto it = ranges.upper_bound(x);
        return it == ranges.begin() ? ranges.end() : std::prev(it);
    }
};
