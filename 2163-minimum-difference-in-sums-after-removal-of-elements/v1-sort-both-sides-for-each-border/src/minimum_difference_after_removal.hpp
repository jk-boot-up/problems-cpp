#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MinimumDifferenceAfterRemoval {
public:
    long long minimumDifference(const std::vector<int>& nums) {
        int n = std::ssize(nums) / 3;
        long long best = LLONG_MAX;
        for (int border = n; border <= 2 * n; ++border) {
            std::vector<int> left = std::vector<int>(nums.begin(), nums.begin() + border);
            std::vector<int> right = std::vector<int>(nums.begin() + border, nums.begin() + 3 * n);
            std::sort(left.begin(), left.end());
            std::sort(right.begin(), right.end());
            long long difference = 0;
            for (int i = 0; i < n; ++i) difference += left[i] - right[std::ssize(right) - 1 - i];
            best = std::min(best, difference);
        }
        return best;
    }
};
