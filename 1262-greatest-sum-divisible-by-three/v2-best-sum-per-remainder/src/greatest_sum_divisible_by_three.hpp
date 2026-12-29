#pragma once

#include <algorithm>
#include <utility>
#include <vector>

class GreatestSumDivisibleByThree {
public:
    int maxSumDivThree(const std::vector<int>& nums) {
        int none = -1'000'000'000;
        std::vector<int> best = {0, none, none};
        for (int x : nums) {
            std::vector<int> next = best;
            for (int r = 0; r < 3; ++r) next[(r + x) % 3] = std::max(next[(r + x) % 3], best[r] + x);
            best = std::move(next);
        }
        return best[0];
    }
};
