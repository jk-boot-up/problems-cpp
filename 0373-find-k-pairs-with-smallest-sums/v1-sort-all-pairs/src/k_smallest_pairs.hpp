#pragma once

#include <algorithm>
#include <vector>

class KSmallestPairs {
public:
    std::vector<std::vector<int>> kSmallestPairs(const std::vector<int>& nums1, const std::vector<int>& nums2, int k) {
        std::vector<std::vector<int>> pairs;
        for (int i = 0; i < std::min(k, static_cast<int>(nums1.size())); ++i)
            for (int j = 0; j < std::min(k, static_cast<int>(nums2.size())); ++j) pairs.push_back({nums1[i], nums2[j]});
        std::stable_sort(pairs.begin(), pairs.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] + a[1] < b[0] + b[1];
        });
        return std::vector<std::vector<int>>(pairs.begin(),
                                             pairs.begin() + std::min(k, static_cast<int>(pairs.size())));
    }
};
