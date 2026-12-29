#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MinMovesEqual {
public:
    int minMoves(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int moves = 0;
        for (int i = std::ssize(nums) - 1; i > 0; --i) moves += nums[i] - nums[0];
        return moves;
    }
};
