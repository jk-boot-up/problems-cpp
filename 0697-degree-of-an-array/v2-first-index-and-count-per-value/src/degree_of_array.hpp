#pragma once

#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class DegreeOfArray {
public:
    int findShortestSubArray(const std::vector<int>& nums) {
        MyHashMap<int, int> first;
        MyHashMap<int, int> count;
        int degree = 0, best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            first.putIfAbsent(nums[i], i);
            int c = ++count[nums[i]], length = i - first.at(nums[i]) + 1;
            if (c > degree || (c == degree && length < best)) {
                degree = c;
                best = length;
            }
        }
        return best;
    }
};
