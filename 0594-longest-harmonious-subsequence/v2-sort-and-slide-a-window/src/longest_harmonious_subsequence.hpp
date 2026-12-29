#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestHarmoniousSubsequence {
public:
    int findLHS(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int best = 0;
        for (int left = 0, right = 0; right < std::ssize(nums); ++right) {
            while (nums[right] - nums[left] > 1) ++left;
            if (nums[right] - nums[left] == 1) best = std::max(best, right - left + 1);
        }
        return best;
    }
};
