#pragma once

#include <algorithm>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class LongestHarmoniousSubsequence {
public:
    int findLHS(const std::vector<int>& nums) {
        MyHashMap<int, int> count;
        for (int x : nums) ++count[x];
        int best = 0;
        for (const auto& e : count) {
            std::optional<int> up = count.get(e.key + 1);
            if (up.has_value()) best = std::max(best, e.value + *up);
        }
        return best;
    }
};
