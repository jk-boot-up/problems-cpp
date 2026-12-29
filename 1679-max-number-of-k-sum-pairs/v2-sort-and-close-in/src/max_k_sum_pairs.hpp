#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaxKSumPairs {
public:
    int maxOperations(std::vector<int> nums, int k) {
        std::sort(nums.begin(), nums.end());
        int left = 0, right = std::ssize(nums) - 1, pairs = 0;
        while (left < right) {
            int sum = nums[left] + nums[right];
            if (sum == k) ++pairs;
            if (sum <= k) ++left;
            if (sum >= k) --right;
        }
        return pairs;
    }
};
