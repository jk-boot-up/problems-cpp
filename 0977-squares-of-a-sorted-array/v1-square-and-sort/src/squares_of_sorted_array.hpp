#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class SquaresOfSortedArray {
public:
    std::vector<int> sortedSquares(const std::vector<int>& nums) {
        std::vector<int> squares(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) squares[i] = nums[i] * nums[i];
        std::sort(squares.begin(), squares.end());
        return squares;
    }
};
