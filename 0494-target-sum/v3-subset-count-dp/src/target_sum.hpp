#pragma once

#include <cstdlib>
#include <vector>

class TargetSum {
public:
    int findTargetSumWays(const std::vector<int>& nums, int target) {
        int total = 0;
        for (int x : nums) total += x;
        if (std::abs(target) > total || (total + target) % 2 != 0) return 0;
        int goal = (total + target) / 2;
        std::vector<int> ways(goal + 1);
        ways[0] = 1;
        for (int x : nums) {
            for (int s = goal; s >= x; --s) ways[s] += ways[s - x];
        }
        return ways[goal];
    }
};
