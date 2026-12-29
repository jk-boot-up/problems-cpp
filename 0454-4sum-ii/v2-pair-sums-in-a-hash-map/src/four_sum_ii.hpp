#pragma once

#include <vector>

#include "my_hash_map.hpp"

class FourSumII {
public:
    int fourSumCount(const std::vector<int>& nums1, const std::vector<int>& nums2, const std::vector<int>& nums3,
                     const std::vector<int>& nums4) {
        MyHashMap<int, int> pairs;
        for (int a : nums1)
            for (int b : nums2) ++pairs[a + b];
        int count = 0;
        for (int c : nums3)
            for (int d : nums4) count += pairs.getOrDefault(-(c + d), 0);
        return count;
    }
};
