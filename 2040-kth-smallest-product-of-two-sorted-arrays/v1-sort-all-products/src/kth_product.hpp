#pragma once

#include <algorithm>
#include <vector>

class KthProduct {
public:
    long long kthSmallestProduct(const std::vector<int>& nums1, const std::vector<int>& nums2, long long k) {
        std::vector<long long> products(nums1.size() * nums2.size());
        int i = 0;
        for (long long a : nums1)
            for (int b : nums2) products[i++] = a * b;
        std::sort(products.begin(), products.end());
        return products[static_cast<int>(k) - 1];
    }
};
