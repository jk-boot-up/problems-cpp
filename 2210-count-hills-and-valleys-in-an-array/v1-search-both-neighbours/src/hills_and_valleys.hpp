#pragma once

#include <iterator>
#include <vector>

class HillsAndValleys {
public:
    int countHillValley(const std::vector<int>& nums) {
        int count = 0;
        for (int i = 1; i < std::ssize(nums); ++i) {
            if (nums[i] == nums[i - 1]) continue;
            int right = i;
            while (right < std::ssize(nums) && nums[right] == nums[i]) ++right;
            if (right == std::ssize(nums)) break;
            if ((nums[i - 1] < nums[i]) == (nums[right] < nums[i])) ++count;
        }
        return count;
    }
};
