#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class RotateArray {
public:
    void rotate(std::vector<int>& nums, int k) {
        int n = std::ssize(nums);
        std::vector<int> rotated(n);
        for (int i = 0; i < n; ++i) {
            rotated[(i + k) % n] = nums[i];
        }
        std::copy_n(rotated.begin(), n, nums.begin());
    }
};
