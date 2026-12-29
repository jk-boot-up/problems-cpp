#pragma once

#include <iterator>
#include <vector>

class MinimumBitwiseArray {
public:
    std::vector<int> minBitwiseArray(const std::vector<int>& nums) {
        std::vector<int> out(nums.size());
        for (int i = 0; i < std::ssize(out); ++i) {
            int x = 1;
            while (x < nums[i] && (x | (x + 1)) != nums[i]) ++x;
            out[i] = x < nums[i] ? x : -1;
        }
        return out;
    }
};
