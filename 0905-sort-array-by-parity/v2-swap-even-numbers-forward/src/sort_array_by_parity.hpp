#pragma once

#include <iterator>
#include <vector>

class SortArrayByParity {
public:
    std::vector<int> sortArrayByParity(std::vector<int> nums) {
        int even = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (nums[i] % 2 != 0) continue;
            int t = nums[i];
            nums[i] = nums[even];
            nums[even++] = t;
        }
        return nums;
    }
};
