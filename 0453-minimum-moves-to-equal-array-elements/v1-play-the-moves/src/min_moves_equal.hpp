#pragma once

#include <iterator>
#include <vector>

class MinMovesEqual {
public:
    int minMoves(std::vector<int> nums) {
        for (int moves = 0;; ++moves) {
            int max = 0;
            bool equal = true;
            for (int i = 1; i < std::ssize(nums); ++i) {
                equal &= nums[i] == nums[0];
                if (nums[i] > nums[max]) max = i;
            }
            if (equal) return moves;
            for (int i = 0; i < std::ssize(nums); ++i)
                if (i != max) ++nums[i];
        }
    }
};
