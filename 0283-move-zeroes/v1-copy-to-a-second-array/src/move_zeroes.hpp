#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MoveZeroes {
public:
    void moveZeroes(std::vector<int>& nums) {
        std::vector<int> result(nums.size());
        int k = 0;
        for (int x : nums)
            if (x != 0) result[k++] = x;
        std::copy_n(result.begin(), std::ssize(nums), nums.begin());
    }
};
