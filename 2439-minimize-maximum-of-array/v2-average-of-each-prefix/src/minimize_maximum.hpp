#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MinimizeMaximum {
public:
    int minimizeArrayValue(const std::vector<int>& nums) {
        long long sum = 0, best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            sum += nums[i];
            best = std::max(best, (sum + i) / (i + 1));
        }
        return static_cast<int>(best);
    }
};
