#pragma once

#include <algorithm>
#include <iterator>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class MaximumPathScore {
public:
    int maxSum(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        int m = std::ssize(nums1), n = std::ssize(nums2);
        MyHashMap<int, int> place;
        for (int j = 0; j < n; ++j) place[nums2[j]] = j;
        std::vector<long long> a(m + 1);
        std::vector<long long> b(n + 1);
        int j = n - 1;
        for (int i = m - 1; i >= 0; --i) {
            std::optional<int> partner = place.get(nums1[i]);
            if (!partner.has_value()) {
                a[i] = nums1[i] + a[i + 1];
                continue;
            }
            for (; j > (*partner); --j) b[j] = nums2[j] + b[j + 1];
            a[i] = b[*partner] = nums1[i] + std::max(a[i + 1], b[(*partner) + 1]);
            j = (*partner) - 1;
        }
        for (; j >= 0; --j) b[j] = nums2[j] + b[j + 1];
        return static_cast<int>(std::max(a[0], b[0]) % 1'000'000'007);
    }
};
