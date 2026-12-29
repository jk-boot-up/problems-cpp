#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class AlmostMissing {
public:
    int largestInteger(const std::vector<int>& nums, int k) {
        int n = std::ssize(nums), best = -1;
        std::vector<int> count(51);
        for (int x : nums) ++count[x];
        for (int i = 0; i < n; ++i) {
            bool possible = k == n || (count[nums[i]] == 1 && (k == 1 || i == 0 || i == n - 1));
            if (possible) best = std::max(best, nums[i]);
        }
        return best;
    }
};
