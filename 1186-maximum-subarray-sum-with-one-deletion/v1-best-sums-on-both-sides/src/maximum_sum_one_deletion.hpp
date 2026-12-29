#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumSumOneDeletion {
public:
    int maximumSum(const std::vector<int>& arr) {
        int n = std::ssize(arr), best = arr[0];
        std::vector<int> end = arr;
        std::vector<int> start = arr;
        for (int i = 1; i < n; ++i) {
            end[i] += std::max(0, end[i - 1]);
            best = std::max(best, end[i]);
        }
        for (int i = n - 2; i >= 0; --i) start[i] += std::max(0, start[i + 1]);
        for (int i = 1; i < n - 1; ++i) best = std::max(best, end[i - 1] + start[i + 1]);
        return best;
    }
};
