#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestSubarrayAfterDeleting {
public:
    int longestSubarray(const std::vector<int>& nums) {
        int n = std::ssize(nums), best = 0;
        std::vector<int> before(n + 1);
        std::vector<int> behind(n + 1);
        for (int i = 0; i < n; ++i) before[i + 1] = nums[i] == 1 ? before[i] + 1 : 0;
        for (int i = n - 1; i >= 0; --i) behind[i] = nums[i] == 1 ? behind[i + 1] + 1 : 0;
        for (int i = 0; i < n; ++i) best = std::max(best, before[i] + behind[i + 1]);
        return best;
    }
};
