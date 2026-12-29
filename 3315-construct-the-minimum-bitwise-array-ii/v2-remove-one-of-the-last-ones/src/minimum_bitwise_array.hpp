#pragma once

#include <iterator>
#include <vector>

class MinimumBitwiseArray {
public:
    std::vector<int> minBitwiseArray(const std::vector<int>& nums) {
        std::vector<int> ans(nums.size());
        for (int i = 0; i < std::ssize(ans); ++i) {
            int x = nums[i], above = (x + 1) & -(x + 1);
            ans[i] = x == 2 ? -1 : x - above / 2;
        }
        return ans;
    }
};
