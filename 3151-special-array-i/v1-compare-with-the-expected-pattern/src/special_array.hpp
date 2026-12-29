#pragma once

#include <iterator>
#include <vector>

class SpecialArray {
public:
    bool isArraySpecial(const std::vector<int>& nums) {
        for (int i = 0; i < std::ssize(nums); ++i)
            if ((nums[i] + i) % 2 != nums[0] % 2) return false;
        return true;
    }
};
