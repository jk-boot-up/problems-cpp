#pragma once

#include <algorithm>
#include <vector>

class IncrementToUnique {
public:
    int minIncrementForUnique(const std::vector<int>& nums) {
        int max = 0;
        for (int x : nums) max = std::max(max, x);
        std::vector<int> count(max + 1);
        for (int x : nums) ++count[x];
        int carried = 0, moves = 0;
        for (int c : count) {
            carried = std::max(0, carried + c - 1);
            moves += carried;
        }
        return moves + carried * (carried - 1) / 2;
    }
};
