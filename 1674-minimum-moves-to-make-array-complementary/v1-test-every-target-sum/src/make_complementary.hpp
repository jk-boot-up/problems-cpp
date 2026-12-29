#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MakeComplementary {
public:
    int minMoves(const std::vector<int>& nums, int limit) {
        int n = std::ssize(nums), best = n;
        for (int target = 2; target <= 2 * limit; ++target) {
            int moves = 0;
            for (int i = 0; i < n / 2; ++i) {
                int a = nums[i], b = nums[n - 1 - i];
                if (a + b == target) continue;
                bool one = target > std::min(a, b) && target <= std::max(a, b) + limit;
                moves += one ? 1 : 2;
            }
            best = std::min(best, moves);
        }
        return best;
    }
};
