#pragma once

#include <algorithm>
#include <vector>

class ValidSubsequenceTwo {
public:
    int maximumLength(const std::vector<int>& nums, int k) {
        int longest = 0;
        for (int r = 0; r < k; ++r) {
            std::vector<int> best(k);
            for (int num : nums) {
                int x = num % k;
                best[x] = best[(r - x + k) % k] + 1;
                longest = std::max(longest, best[x]);
            }
        }
        return longest;
    }
};
