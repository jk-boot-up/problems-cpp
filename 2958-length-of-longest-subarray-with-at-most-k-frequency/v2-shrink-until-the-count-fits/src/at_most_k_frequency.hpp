#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class AtMostKFrequency {
public:
    int maxSubarrayLength(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> count;
        int best = 0;
        for (int left = 0, right = 0; right < std::ssize(nums); ++right) {
            ++count[nums[right]];
            while (count.at(nums[right]) > k) --count[nums[left++]];
            best = std::max(best, right - left + 1);
        }
        return best;
    }
};
