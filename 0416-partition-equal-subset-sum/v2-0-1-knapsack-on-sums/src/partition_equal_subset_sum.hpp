#pragma once

#include <vector>

class PartitionEqualSubsetSum {
public:
    bool canPartition(const std::vector<int>& nums) {
        int total = 0;
        for (int x : nums) total += x;
        if (total % 2 == 1) return false;
        int target = total / 2;
        std::vector<bool> can(target + 1);
        can[0] = true;
        for (int x : nums) {
            for (int s = target; s >= x; --s) can[s] = can[s] || can[s - x];
        }
        return can[target];
    }
};
