#pragma once

#include <vector>

#include "my_hash_map.hpp"

class FindSumPairs {
    std::vector<int> nums1;
    std::vector<int> nums2;
    MyHashMap<int, int> count_;

public:
    FindSumPairs(const std::vector<int>& nums1, std::vector<int> nums2) : nums1(nums1), nums2(nums2) {
        for (int x : nums2) ++count_[x];
    }

    void add(int index, int val) {
        --count_[nums2[index]];
        nums2[index] += val;
        ++count_[nums2[index]];
    }

    int count(int tot) {
        int pairs = 0;
        for (int x : nums1) pairs += count_.getOrDefault(tot - x, 0);
        return pairs;
    }
};
