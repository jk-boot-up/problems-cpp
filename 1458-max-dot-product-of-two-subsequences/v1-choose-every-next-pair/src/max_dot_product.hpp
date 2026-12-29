#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MaxDotProduct {
public:
    int maxDotProduct(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        int best = INT_MIN;
        for (int i = 0; i < std::ssize(nums1); ++i)
            for (int j = 0; j < std::ssize(nums2); ++j)
                best = std::max(best, nums1[i] * nums2[j] + std::max(0, rest(nums1, nums2, i + 1, j + 1)));
        return best;
    }

private:
    int rest(const std::vector<int>& a, const std::vector<int>& b, int from1, int from2) {
        int best = 0;  // stop here
        for (int i = from1; i < std::ssize(a); ++i)
            for (int j = from2; j < std::ssize(b); ++j) best = std::max(best, a[i] * b[j] + rest(a, b, i + 1, j + 1));
        return best;
    }
};
