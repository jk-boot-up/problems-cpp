#pragma once

#include <iterator>
#include <optional>
#include <stdexcept>
#include <vector>

#include "my_hash_map.hpp"

class TwoSum {
public:
    std::vector<int> twoSum(const std::vector<int>& nums, int target) {
        MyHashMap<int, int> seen;
        for (int i = 0; i < std::ssize(nums); ++i) {
            std::optional<int> j = seen.get(target - nums[i]);
            if (j.has_value()) {
                return {*j, i};
            }
            seen[nums[i]] = i;
        }
        throw std::invalid_argument("No solution");
    }
};
