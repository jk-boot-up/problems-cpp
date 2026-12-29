#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class MaximumOr {
public:
    long long maximumOr(const std::vector<int>& nums, int k) {
        int n = std::ssize(nums);
        std::vector<int> suffix(n + 1);
        for (int i = n - 1; i >= 0; --i) suffix[i] = suffix[i + 1] | nums[i];
        long long best = 0;
        int prefix = 0;
        for (int i = 0; i < n; ++i) {
            best = std::max(best, prefix | (static_cast<long long>(nums[i]) << k) | suffix[i + 1]);
            prefix |= nums[i];
        }
        return best;
    }
};
