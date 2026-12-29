#pragma once

#include <iterator>
#include <vector>

class RemoveDuplicates {
public:
    int removeDuplicates(std::vector<int>& nums) {
        int k = 1;
        for (int i = 1; i < std::ssize(nums); ++i) {
            if (nums[i] != nums[k - 1]) {
                nums[k++] = nums[i];
            }
        }
        return k;
    }
};
