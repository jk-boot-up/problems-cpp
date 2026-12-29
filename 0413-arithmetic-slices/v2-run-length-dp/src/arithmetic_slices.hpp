#pragma once

#include <iterator>
#include <vector>

class ArithmeticSlices {
public:
    int numberOfArithmeticSlices(const std::vector<int>& nums) {
        int total = 0, cur = 0;
        for (int i = 2; i < std::ssize(nums); ++i) {
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) total += ++cur;
            else cur = 0;
        }
        return total;
    }
};
