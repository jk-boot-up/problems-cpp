#pragma once

#include <algorithm>
#include <vector>

class UniqueSubarraySum {
public:
    int maxSum(const std::vector<int>& nums) {
        std::vector<bool> used(101);
        int sum = 0, largest = nums[0];
        for (int x : nums) {
            largest = std::max(largest, x);
            if (x <= 0 || used[x]) continue;
            used[x] = true;
            sum += x;
        }
        return largest > 0 ? sum : largest;
    }
};
