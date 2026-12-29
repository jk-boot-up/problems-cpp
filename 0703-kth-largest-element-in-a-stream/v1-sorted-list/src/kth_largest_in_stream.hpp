#pragma once

#include <algorithm>
#include <vector>

class KthLargestInStream {
    int k;
    std::vector<int> sorted;

public:
    KthLargestInStream(int k, const std::vector<int>& nums) : k(k), sorted(nums) {
        std::sort(sorted.begin(), sorted.end());
    }

    int add(int val) {
        sorted.insert(std::lower_bound(sorted.begin(), sorted.end(), val), val);
        return sorted[sorted.size() - k];
    }
};
