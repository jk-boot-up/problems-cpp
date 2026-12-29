#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MinimumAbsDifference {
public:
    std::vector<std::vector<int>> minimumAbsDifference(const std::vector<int>& arr) {
        std::vector<std::vector<int>> pairs;
        int best = INT_MAX;
        for (int i = 0; i < std::ssize(arr); ++i) {
            for (int j = i + 1; j < std::ssize(arr); ++j) {
                auto [lo, hi] = std::minmax(arr[i], arr[j]);
                if (hi - lo < best) {
                    best = hi - lo;
                    pairs.clear();
                }
                if (hi - lo == best) pairs.push_back({lo, hi});
            }
        }
        std::sort(pairs.begin(), pairs.end());
        return pairs;
    }
};
