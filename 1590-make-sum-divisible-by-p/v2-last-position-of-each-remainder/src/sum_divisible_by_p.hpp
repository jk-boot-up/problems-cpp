#pragma once

#include <algorithm>
#include <iterator>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class SumDivisibleByP {
public:
    int minSubarray(const std::vector<int>& nums, int p) {
        int target = 0, prefix = 0, best = std::ssize(nums);
        for (int x : nums) target = static_cast<int>((static_cast<long long>(target) + x) % p);
        if (target == 0) return 0;
        MyHashMap<int, int> last;
        last[0] = -1;
        for (int i = 0; i < std::ssize(nums); ++i) {
            prefix = static_cast<int>((static_cast<long long>(prefix) + nums[i]) % p);
            std::optional<int> before = last.get((prefix - target + p) % p);
            if (before.has_value()) best = std::min(best, i - (*before));
            last[prefix] = i;
        }
        return best == std::ssize(nums) ? -1 : best;
    }
};
