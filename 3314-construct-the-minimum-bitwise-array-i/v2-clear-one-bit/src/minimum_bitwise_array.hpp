#pragma once

#include <iterator>
#include <vector>

class MinimumBitwiseArray {
public:
    std::vector<int> minBitwiseArray(const std::vector<int>& nums) {
        std::vector<int> out(nums.size());
        for (int i = 0; i < std::ssize(out); ++i) {
            int p = nums[i], low = ~p & (p + 1);
            out[i] = p == 2 ? -1 : p - low / 2;
        }
        return out;
    }
};
