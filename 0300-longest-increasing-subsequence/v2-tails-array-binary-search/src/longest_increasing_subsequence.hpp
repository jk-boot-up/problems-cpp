#pragma once

#include <numeric>
#include <vector>

class LongestIncreasingSubsequence {
public:
    int lengthOfLIS(const std::vector<int>& nums) {
        std::vector<int> tails(nums.size());
        int size = 0;
        for (int x : nums) {
            int lo = 0, hi = size;
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (tails[mid] < x) lo = mid + 1;
                else hi = mid;
            }
            tails[lo] = x;
            if (lo == size) ++size;
        }
        return size;
    }
};
