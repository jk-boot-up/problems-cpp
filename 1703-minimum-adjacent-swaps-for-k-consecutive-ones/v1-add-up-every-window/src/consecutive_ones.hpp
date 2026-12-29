#pragma once

#include <algorithm>
#include <climits>
#include <cstdlib>
#include <iterator>
#include <vector>

class ConsecutiveOnes {
public:
    int minMoves(const std::vector<int>& nums, int k) {
        std::vector<int> at;
        for (int i = 0; i < std::ssize(nums); ++i)
            if (nums[i] == 1) at.push_back(i);
        int best = INT_MAX;
        for (int i = 0; i + k <= std::ssize(at); ++i) {
            int mid = i + k / 2, cost = 0;
            for (int j = i; j < i + k; ++j) cost += std::abs(at[j] - at[mid]) - std::abs(j - mid);
            best = std::min(best, cost);
        }
        return best;
    }
};
