#pragma once

#include <iterator>
#include <vector>

class SmallerThanCurrent {
public:
    std::vector<int> smallerNumbersThanCurrent(const std::vector<int>& nums) {
        std::vector<int> less(102);
        for (int x : nums) ++less[x + 1];
        for (int v = 1; v < std::ssize(less); ++v) less[v] += less[v - 1];
        std::vector<int> out(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) out[i] = less[nums[i]];
        return out;
    }
};
