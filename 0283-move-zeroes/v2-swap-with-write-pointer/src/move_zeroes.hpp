#pragma once

#include <iterator>
#include <vector>

class MoveZeroes {
public:
    void moveZeroes(std::vector<int>& nums) {
        int k = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (nums[i] != 0) {
                int t = nums[k];
                nums[k++] = nums[i];
                nums[i] = t;
            }
        }
    }
};
