#pragma once

#include <iterator>
#include <vector>

class ArithmeticSlices {
public:
    int numberOfArithmeticSlices(const std::vector<int>& nums) {
        int count = 0;
        for (int i = 0; i + 2 < std::ssize(nums); ++i)
            for (int j = i + 2; j < std::ssize(nums) && nums[j] - nums[j - 1] == nums[i + 1] - nums[i]; ++j) ++count;
        return count;
    }
};
