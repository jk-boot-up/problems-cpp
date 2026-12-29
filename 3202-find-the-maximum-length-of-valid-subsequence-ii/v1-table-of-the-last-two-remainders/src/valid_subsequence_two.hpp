#pragma once

#include <algorithm>
#include <vector>

class ValidSubsequenceTwo {
public:
    int maximumLength(const std::vector<int>& nums, int k) {
        std::vector<std::vector<int>> length(k, std::vector<int>(k));
        int longest = 0;
        for (int num : nums) {
            int x = num % k;
            for (int a = 0; a < k; ++a) {
                length[a][x] = length[x][a] + 1;
                longest = std::max(longest, length[a][x]);
            }
        }
        return longest;
    }
};
