#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MaximumSubsequenceScore {
public:
    long long maxScore(const std::vector<int>& nums1, const std::vector<int>& nums2, int k) {
        return best(nums1, nums2, 0, k, 0, INT_MAX);
    }

private:
    long long best(const std::vector<int>& a, const std::vector<int>& b, int i, int left, long long sum, int least) {
        if (left == 0) return sum * least;
        if (i == std::ssize(a)) return -1;
        long long take = best(a, b, i + 1, left - 1, sum + a[i], std::min(least, b[i]));
        return std::max(take, best(a, b, i + 1, left, sum, least));
    }
};
