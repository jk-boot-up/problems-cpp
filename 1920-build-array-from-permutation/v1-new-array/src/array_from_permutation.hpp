#pragma once

#include <iterator>
#include <vector>

class ArrayFromPermutation {
public:
    std::vector<int> buildArray(const std::vector<int>& nums) {
        std::vector<int> ans(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) ans[i] = nums[nums[i]];
        return ans;
    }
};
