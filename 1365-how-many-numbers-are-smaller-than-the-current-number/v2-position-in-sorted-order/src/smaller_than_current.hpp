#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class SmallerThanCurrent {
public:
    std::vector<int> smallerNumbersThanCurrent(const std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        MyHashMap<int, int> first;
        for (int i = 0; i < std::ssize(sorted); ++i) first.putIfAbsent(sorted[i], i);
        std::vector<int> out(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) out[i] = first.at(nums[i]);
        return out;
    }
};
