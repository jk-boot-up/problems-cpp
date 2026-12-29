#pragma once

#include <iterator>
#include <vector>

class MinimumBitwiseArray {
public:
    std::vector<int> minBitwiseArray(const std::vector<int>& nums) {
        std::vector<int> ans(nums.size());
        for (int i = 0; i < std::ssize(ans); ++i) {
            int x = nums[i];
            ans[i] = -1;
            for (int bit = 1 << 29; bit > 0 && ans[i] < 0; bit >>= 1) {
                int a = x - bit;
                if ((x & bit) != 0 && (a | (a + 1)) == x) ans[i] = a;
            }
        }
        return ans;
    }
};
