#pragma once

#include <vector>

#include "my_hash_map.hpp"

class IntersectionOfTwoArraysII {
public:
    std::vector<int> intersect(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        MyHashMap<int, int> count;
        for (int x : nums1) ++count[x];
        std::vector<int> out;
        for (int x : nums2) {
            int c = count.getOrDefault(x, 0);
            if (c > 0) {
                out.push_back(x);
                count[x] = c - 1;
            }
        }
        return out;
    }
};
