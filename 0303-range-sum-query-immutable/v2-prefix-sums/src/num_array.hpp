#pragma once

#include <iterator>
#include <vector>

class NumArray {
    std::vector<int> prefix;

public:
    explicit NumArray(const std::vector<int>& nums) {
        prefix = std::vector<int>(nums.size() + 1);
        for (int i = 0; i < std::ssize(nums); ++i) prefix[i + 1] = prefix[i] + nums[i];
    }

    int sumRange(int left, int right) { return prefix[right + 1] - prefix[left]; }
};
