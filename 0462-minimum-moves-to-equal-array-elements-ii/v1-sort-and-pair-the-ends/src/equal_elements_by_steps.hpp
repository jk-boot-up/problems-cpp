#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class EqualElementsBySteps {
public:
    int minMoves2(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int moves = 0;
        for (int l = 0, r = std::ssize(nums) - 1; l < r; ++l, --r) moves += nums[r] - nums[l];
        return moves;
    }
};
