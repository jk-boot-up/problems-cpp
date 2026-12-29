#pragma once

#include <vector>

class CombinationSumIV {
public:
    int combinationSum4(const std::vector<int>& nums, int target) {
        std::vector<unsigned> ways(target + 1);
        ways[0] = 1;
        for (int t = 1; t <= target; ++t)
            for (int x : nums)
                if (x <= t) ways[t] += ways[t - x];
        return static_cast<int>(ways[target]);
    }
};
