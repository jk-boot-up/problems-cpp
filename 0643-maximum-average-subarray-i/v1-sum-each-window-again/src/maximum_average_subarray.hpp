#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MaximumAverageSubarray {
public:
    double findMaxAverage(const std::vector<int>& nums, int k) {
        int best = INT_MIN;
        for (int start = 0; start + k <= std::ssize(nums); ++start) {
            int sum = 0;
            for (int i = start; i < start + k; ++i) sum += nums[i];
            best = std::max(best, sum);
        }
        return static_cast<double>(best) / k;
    }
};
