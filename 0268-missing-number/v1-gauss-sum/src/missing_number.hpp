#pragma once

#include <iterator>
#include <vector>

class MissingNumber {
public:
    int missingNumber(const std::vector<int>& nums) {
        int n = std::ssize(nums), sum = n * (n + 1) / 2;
        for (int x : nums) sum -= x;
        return sum;
    }
};
