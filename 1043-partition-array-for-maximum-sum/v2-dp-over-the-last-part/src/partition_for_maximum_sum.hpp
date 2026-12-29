#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class PartitionForMaximumSum {
public:
    int maxSumAfterPartitioning(const std::vector<int>& arr, int k) {
        std::vector<int> best(arr.size() + 1);
        for (int i = 1; i <= std::ssize(arr); ++i) {
            int max = 0;
            for (int length = 1; length <= std::min(k, i); ++length) {
                max = std::max(max, arr[i - length]);
                best[i] = std::max(best[i], best[i - length] + max * length);
            }
        }
        return best[std::ssize(arr)];
    }
};
