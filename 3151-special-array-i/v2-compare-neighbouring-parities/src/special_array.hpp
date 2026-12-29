#pragma once

#include <iterator>
#include <vector>

class SpecialArray {
public:
    bool isArraySpecial(const std::vector<int>& nums) {
        for (int i = 1; i < std::ssize(nums); ++i)
            if (nums[i] % 2 == nums[i - 1] % 2) return false;
        return true;
    }
};
