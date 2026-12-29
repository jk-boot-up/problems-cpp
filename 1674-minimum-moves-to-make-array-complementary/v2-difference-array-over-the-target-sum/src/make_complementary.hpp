#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MakeComplementary {
public:
    int minMoves(const std::vector<int>& nums, int limit) {
        int n = std::ssize(nums);
        std::vector<int> change(2 * limit + 2);
        for (int i = 0; i < n / 2; ++i) {
            int a = std::min(nums[i], nums[n - 1 - i]), b = std::max(nums[i], nums[n - 1 - i]);
            --change[a + 1];          // from 2 moves to 1
            --change[a + b];          // to 0
            ++change[a + b + 1];      // back to 1
            ++change[b + limit + 1];  // back to 2
        }
        int moves = n, best = n;
        for (int target = 2; target <= 2 * limit; ++target) {
            moves += change[target];
            best = std::min(best, moves);
        }
        return best;
    }
};
