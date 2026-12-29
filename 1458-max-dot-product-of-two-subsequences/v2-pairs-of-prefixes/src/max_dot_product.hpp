#pragma once

#include <algorithm>
#include <climits>
#include <iterator>
#include <vector>

class MaxDotProduct {
public:
    int maxDotProduct(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        int m = std::ssize(nums2);
        std::vector<int> best(m + 1, INT_MIN);
        for (int a : nums1) {
            int diagonal = INT_MIN;
            for (int j = 1; j <= m; ++j) {
                int above = best[j];
                int paired = a * nums2[j - 1] + std::max(0, diagonal);
                best[j] = std::max(paired, std::max(above, best[j - 1]));
                diagonal = above;
            }
        }
        return best[m];
    }
};
