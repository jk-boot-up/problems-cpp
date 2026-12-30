#pragma once

#include <iterator>
#include <numeric>
#include <vector>

class ScoreBelowK {
public:
    long long countSubarrays(const std::vector<int>& nums, long long k) {
        std::vector<long long> prefix(nums.size() + 1);
        long long total = 0;
        for (int end = 1; end <= std::ssize(nums); ++end) {
            prefix[end] = prefix[end - 1] + nums[end - 1];
            int lo = 0, hi = end;
            while (lo < hi) {
                int start = std::midpoint(lo, hi);
                if ((prefix[end] - prefix[start]) * (end - start) < k) hi = start;
                else lo = start + 1;
            }
            total += end - lo;
        }
        return total;
    }
};
