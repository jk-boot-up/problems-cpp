#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumSumOneDeletion {
public:
    int maximumSum(const std::vector<int>& arr) {
        int full = arr[0], cut = arr[0], best = arr[0];
        for (int i = 1; i < std::ssize(arr); ++i) {
            cut = std::max(full, cut + arr[i]);
            full = std::max(full, 0) + arr[i];
            best = std::max(best, std::max(full, cut));
        }
        return best;
    }
};
