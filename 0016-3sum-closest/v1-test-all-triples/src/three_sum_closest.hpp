#pragma once

#include <cstdlib>
#include <iterator>
#include <vector>

class ThreeSumClosest {
public:
    int threeSumClosest(const std::vector<int>& nums, int target) {
        int n = std::ssize(nums), best = nums[0] + nums[1] + nums[2];
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j < n; ++j) {
                for (int k = j + 1; k < n; ++k) {
                    int sum = nums[i] + nums[j] + nums[k];
                    if (std::abs(sum - target) < std::abs(best - target)) best = sum;
                }
            }
        }
        return best;
    }
};
