#pragma once

#include <iterator>
#include <vector>

class BinarySubarraysWithSum {
public:
    int numSubarraysWithSum(const std::vector<int>& nums, int goal) {
        int count = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int sum = 0;
            for (int j = i; j < std::ssize(nums) && sum <= goal; ++j) {
                sum += nums[j];
                if (sum == goal) ++count;
            }
        }
        return count;
    }
};
