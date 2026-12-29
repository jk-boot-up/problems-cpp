#pragma once

#include <iterator>
#include <vector>

class MissingNumber {
public:
    int missingNumber(const std::vector<int>& nums) {
        int x = std::ssize(nums);
        for (int i = 0; i < std::ssize(nums); ++i) x ^= i ^ nums[i];
        return x;
    }
};
