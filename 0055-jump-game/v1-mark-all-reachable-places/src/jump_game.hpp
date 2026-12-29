#pragma once

#include <iterator>
#include <vector>

class JumpGame {
public:
    bool canJump(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<bool> reachable(n);
        reachable[0] = true;
        for (int i = 0; i < n; ++i) {
            if (!reachable[i]) continue;
            for (int j = i + 1; j < n && j <= i + nums[i]; ++j) reachable[j] = true;
        }
        return reachable[n - 1];
    }
};
