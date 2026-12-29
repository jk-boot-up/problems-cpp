#pragma once

#include <vector>

#include "my_hash_set.hpp"

class DifferenceOfTwoArrays {
public:
    std::vector<std::vector<int>> findDifference(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        MyHashSet<int> a;
        MyHashSet<int> b;
        for (int x : nums1) a.insert(x);
        for (int x : nums2) b.insert(x);
        std::vector<int> onlyA;
        std::vector<int> onlyB;
        for (int x : a)
            if (!b.contains(x)) onlyA.push_back(x);
        for (int x : b)
            if (!a.contains(x)) onlyB.push_back(x);
        return {onlyA, onlyB};
    }
};
