#pragma once

#include <iterator>
#include <vector>

class HillsAndValleys {
public:
    int countHillValley(const std::vector<int>& nums) {
        int count = 0, left = nums[0];
        for (int i = 1; i < std::ssize(nums) - 1; ++i) {
            int x = nums[i], right = nums[i + 1];
            if (x == right) continue;
            if ((left < x && right < x) || (left > x && right > x)) ++count;
            left = x;
        }
        return count;
    }
};
