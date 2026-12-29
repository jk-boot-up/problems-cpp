#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class UniqueSubarraySum {
public:
    int maxSum(const std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        int sum = sorted.back();
        for (int i = std::ssize(sorted) - 2; i >= 0 && sorted[i] > 0; --i)
            if (sorted[i] != sorted[i + 1]) sum += sorted[i];
        return sum;
    }
};
