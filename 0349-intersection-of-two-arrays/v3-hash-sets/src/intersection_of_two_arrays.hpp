#pragma once

#include <vector>

#include "my_hash_set.hpp"

class IntersectionOfTwoArrays {
public:
    std::vector<int> intersection(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        MyHashSet<int> set;
        for (int x : nums1) set.insert(x);
        std::vector<int> out;
        for (int x : nums2) {
            if (set.erase(x)) out.push_back(x);
        }
        return out;
    }
};
