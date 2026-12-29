#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class LongestArithmeticSubsequence {
public:
    int longestArithSeqLength(const std::vector<int>& nums) {
        std::vector<std::vector<int>> length(nums.size(), std::vector<int>(1001));  // sequence length minus 1
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int j = 0; j < i; ++j) {
                int d = nums[i] - nums[j] + 500;
                length[i][d] = std::max(length[i][d], length[j][d] + 1);
                best = std::max(best, length[i][d]);
            }
        }
        return best + 1;
    }
};
