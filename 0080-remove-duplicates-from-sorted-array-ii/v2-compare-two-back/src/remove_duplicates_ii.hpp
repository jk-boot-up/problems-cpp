#pragma once

#include <vector>

class RemoveDuplicatesII {
public:
    int removeDuplicates(std::vector<int>& nums) {
        int k = 0;
        for (int x : nums) {
            if (k < 2 || x != nums[k - 2]) {
                nums[k++] = x;
            }
        }
        return k;
    }
};
