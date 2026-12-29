#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class DegreeOfArray {
public:
    int findShortestSubArray(const std::vector<int>& nums) {
        int degree = 0, best = std::ssize(nums);
        MyHashMap<int, int> all;
        for (int x : nums) degree = std::max(degree, ++all[x]);
        for (int i = 0; i < std::ssize(nums); ++i) {
            MyHashMap<int, int> count;
            for (int j = i; j < std::ssize(nums); ++j) {
                if ((++count[nums[j]]) == degree) {
                    best = std::min(best, j - i + 1);
                    break;
                }
            }
        }
        return best;
    }
};
