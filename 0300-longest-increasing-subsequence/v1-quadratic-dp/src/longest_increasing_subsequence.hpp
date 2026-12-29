#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestIncreasingSubsequence {
public:
    int lengthOfLIS(const std::vector<int>& nums) {
        int n = std::ssize(nums), best = 0;
        std::vector<int> len(n);
        for (int i = 0; i < n; ++i) {
            len[i] = 1;
            for (int j = 0; j < i; ++j) {
                if (nums[j] < nums[i]) len[i] = std::max(len[i], len[j] + 1);
            }
            best = std::max(best, len[i]);
        }
        return best;
    }
};
