#pragma once

#include <iterator>
#include <stdexcept>
#include <vector>

#include "my_hash_map.hpp"

class MajorityElement {
public:
    int majorityElement(const std::vector<int>& nums) {
        MyHashMap<int, int> count;
        for (int x : nums) {
            if ((++count[x]) > std::ssize(nums) / 2) {
                return x;
            }
        }
        throw std::invalid_argument("No majority element");
    }
};
