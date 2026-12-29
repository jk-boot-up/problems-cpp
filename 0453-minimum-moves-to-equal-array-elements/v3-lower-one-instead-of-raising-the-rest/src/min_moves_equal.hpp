#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MinMovesEqual {
public:
    int minMoves(const std::vector<int>& nums) {
        long long sum = 0;
        int min = INT_MAX;
        for (int x : nums) {
            sum += x;
            min = std::min(min, x);
        }
        return static_cast<int>(sum - static_cast<long long>(min) * std::ssize(nums));
    }
};
