#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class Pattern132 {
public:
    bool find132pattern(const std::vector<int>& nums) {
        int min = INT_MAX;
        for (int j = 0; j < std::ssize(nums); ++j) {
            min = std::min(min, nums[j]);
            for (int k = j + 1; k < std::ssize(nums); ++k)
                if (min < nums[k] && nums[k] < nums[j]) return true;
        }
        return false;
    }
};
