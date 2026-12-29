#pragma once

#include <climits>
#include <cstdlib>
#include <iterator>
#include <vector>

#include "my_hash_set.hpp"

class MinimumAreaRectangle {
public:
    int minAreaRect(const std::vector<std::vector<int>>& points) {
        MyHashSet<int> set;
        for (const std::vector<int>& p : points) set.insert(p[0] * 40'001 + p[1]);
        int best = INT_MAX;
        for (int i = 0; i < std::ssize(points); ++i) {
            for (int j = i + 1; j < std::ssize(points); ++j) {
                const std::vector<int>& a = points[i];
                const std::vector<int>& b = points[j];
                int area = std::abs(a[0] - b[0]) * std::abs(a[1] - b[1]);
                if (area == 0 || area >= best) continue;
                if (set.contains(a[0] * 40'001 + b[1]) && set.contains(b[0] * 40'001 + a[1])) best = area;
            }
        }
        return best == INT_MAX ? 0 : best;
    }
};
