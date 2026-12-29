#pragma once

#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class MajorityElementII {
public:
    std::vector<int> majorityElement(const std::vector<int>& nums) {
        MyHashMap<int, int> count;
        std::vector<int> out;
        for (int x : nums)
            if ((++count[x]) == std::ssize(nums) / 3 + 1) out.push_back(x);
        return out;
    }
};
