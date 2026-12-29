#pragma once

#include <iterator>
#include <vector>

class PartitionKSubsets {
public:
    bool canPartitionKSubsets(const std::vector<int>& nums, int k) {
        int sum = 0, n = std::ssize(nums);
        for (int x : nums) sum += x;
        if (sum % k != 0) return false;
        int target = sum / k;
        std::vector<int> fill(1 << n, -1);
        fill[0] = 0;
        for (int mask = 0; mask < 1 << n; ++mask) {
            if (fill[mask] < 0) continue;
            for (int i = 0; i < n; ++i)
                if (((mask >> i) & 1) == 0 && fill[mask] + nums[i] <= target)
                    fill[mask | (1 << i)] = (fill[mask] + nums[i]) % target;
        }
        return fill[(1 << n) - 1] == 0;
    }
};
