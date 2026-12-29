#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class HouseRobberII {
public:
    int rob(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        if (n == 1) return nums[0];
        return std::max(robLine(nums, 0, n - 2), robLine(nums, 1, n - 1));
    }

private:
    static int robLine(const std::vector<int>& nums, int lo, int hi) {
        int prev2 = 0, prev1 = 0;
        for (int i = lo; i <= hi; ++i) {
            int cur = std::max(prev1, prev2 + nums[i]);
            prev2 = prev1;
            prev1 = cur;
        }
        return prev1;
    }
};
