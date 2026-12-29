#pragma once

#include <algorithm>
#include <vector>

class PartitionForMaximumSum {
public:
    int maxSumAfterPartitioning(const std::vector<int>& arr, int k) { return best(arr, k, 0); }

private:
    int best(const std::vector<int>& arr, int k, int from) {
        int max = 0, result = 0;
        for (int to = from; to < std::min(static_cast<int>(arr.size()), from + k); ++to) {
            max = std::max(max, arr[to]);
            result = std::max(result, max * (to - from + 1) + best(arr, k, to + 1));
        }
        return result;
    }
};
