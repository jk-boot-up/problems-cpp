#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumAverageSubarray {
public:
    double findMaxAverage(const std::vector<int>& nums, int k) {
        long long sum = 0;
        for (int i = 0; i < k; ++i) sum += nums[i];
        long long best = sum;
        for (int i = k; i < std::ssize(nums); ++i) {
            sum += nums[i] - nums[i - k];
            best = std::max(best, sum);
        }
        return static_cast<double>(best) / k;
    }
};
