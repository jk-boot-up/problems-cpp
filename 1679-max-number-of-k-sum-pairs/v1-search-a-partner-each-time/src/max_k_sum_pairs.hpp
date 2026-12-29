#pragma once

#include <iterator>
#include <vector>

class MaxKSumPairs {
public:
    int maxOperations(const std::vector<int>& nums, int k) {
        std::vector<bool> used(nums.size());
        int pairs = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int j = i + 1; j < std::ssize(nums) && !used[i]; ++j) {
                if (used[j] || nums[i] + nums[j] != k) continue;
                used[i] = used[j] = true;
                ++pairs;
            }
        }
        return pairs;
    }
};
