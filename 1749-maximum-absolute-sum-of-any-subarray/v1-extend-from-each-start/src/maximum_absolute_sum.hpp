#pragma once

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <vector>

class MaximumAbsoluteSum {
public:
    int maxAbsoluteSum(const std::vector<int>& nums) {
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int sum = 0;
            for (int j = i; j < std::ssize(nums); ++j) {
                sum += nums[j];
                best = std::max(best, std::abs(sum));
            }
        }
        return best;
    }
};
