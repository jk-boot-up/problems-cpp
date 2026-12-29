#pragma once

#include <algorithm>
#include <vector>

class IncrementToUnique {
public:
    int minIncrementForUnique(const std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        int moves = 0, next = 0;
        for (int x : sorted) {
            next = std::max(next, x);
            moves += next - x;
            ++next;
        }
        return moves;
    }
};
