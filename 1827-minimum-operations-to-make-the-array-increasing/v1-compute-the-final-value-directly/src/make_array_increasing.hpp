#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MakeArrayIncreasing {
public:
    int minOperations(const std::vector<int>& nums) {
        int operations = 0, max = INT_MIN;
        for (int i = 0; i < std::ssize(nums); ++i) {
            max = std::max(max, nums[i] - i);
            operations += max + i - nums[i];
        }
        return operations;
    }
};
