#pragma once

#include <iterator>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class ContainsDuplicateII {
public:
    bool containsNearbyDuplicate(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> last;
        for (int i = 0; i < std::ssize(nums); ++i) {
            std::optional<int> j = last.get(nums[i]);
            if (j.has_value() && i - *j <= k) {
                return true;
            }
            last[nums[i]] = i;
        }
        return false;
    }
};
