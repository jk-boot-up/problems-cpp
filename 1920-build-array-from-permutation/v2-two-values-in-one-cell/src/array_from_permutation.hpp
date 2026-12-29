#pragma once

#include <iterator>
#include <vector>

class ArrayFromPermutation {
public:
    std::vector<int> buildArray(std::vector<int> nums) {
        int n = std::ssize(nums);
        for (int i = 0; i < n; ++i) nums[i] += n * (nums[nums[i]] % n);
        for (int i = 0; i < n; ++i) nums[i] /= n;
        return nums;
    }
};
