#pragma once

#include <vector>

class BinarySubarraysWithSum {
public:
    int numSubarraysWithSum(const std::vector<int>& nums, int goal) {
        std::vector<int> seen(nums.size() + 1);
        seen[0] = 1;
        int sum = 0, count = 0;
        for (int x : nums) {
            sum += x;
            if (sum >= goal) count += seen[sum - goal];
            ++seen[sum];
        }
        return count;
    }
};
