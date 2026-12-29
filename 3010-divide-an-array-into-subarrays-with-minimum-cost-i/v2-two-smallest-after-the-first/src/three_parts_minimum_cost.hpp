#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class ThreePartsMinimumCost {
public:
    int minimumCost(const std::vector<int>& nums) {
        int first = INT_MAX, second = INT_MAX;
        for (int i = 1; i < std::ssize(nums); ++i) {
            if (nums[i] < first) {
                second = first;
                first = nums[i];
            } else second = std::min(second, nums[i]);
        }
        return nums[0] + first + second;
    }
};
