#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumAscendingSum {
public:
    int maxAscendingSum(const std::vector<int>& nums) {
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int sum = nums[i];
            for (int j = i + 1; j < std::ssize(nums) && nums[j] > nums[j - 1]; ++j) sum += nums[j];
            best = std::max(best, sum);
        }
        return best;
    }
};
