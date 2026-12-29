#pragma once

#include <algorithm>
#include <vector>

class MaxConsecutiveOnes {
public:
    int findMaxConsecutiveOnes(const std::vector<int>& nums) {
        int run = 0, best = 0;
        for (int x : nums) {
            run = x == 1 ? run + 1 : 0;
            best = std::max(best, run);
        }
        return best;
    }
};
