#pragma once

#include <iterator>
#include <vector>

class SmallerThanCurrent {
public:
    std::vector<int> smallerNumbersThanCurrent(const std::vector<int>& nums) {
        std::vector<int> out(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int x : nums)
                if (x < nums[i]) ++out[i];
        return out;
    }
};
