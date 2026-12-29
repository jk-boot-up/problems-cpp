#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MinimumAbsDifference {
public:
    std::vector<std::vector<int>> minimumAbsDifference(const std::vector<int>& arr) {
        std::vector<int> a = arr;
        std::sort(a.begin(), a.end());
        std::vector<std::vector<int>> pairs;
        int best = INT_MAX;
        for (int i = 1; i < std::ssize(a); ++i) {
            int gap = a[i] - a[i - 1];
            if (gap < best) {
                best = gap;
                pairs.clear();
            }
            if (gap == best) pairs.push_back({a[i - 1], a[i]});
        }
        return pairs;
    }
};
