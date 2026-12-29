#pragma once

#include <algorithm>
#include <iterator>
#include <optional>
#include <vector>

#include "my_hash_map.hpp"

class ClosestEqualElement {
public:
    std::vector<int> solveQueries(const std::vector<int>& nums, const std::vector<int>& queries) {
        int n = std::ssize(nums);
        std::vector<int> distance(n, n);
        MyHashMap<int, int> last;
        for (int i = 0; i < 2 * n; ++i) {
            std::optional<int> before = last.get(nums[i % n]);
            last[nums[i % n]] = i;
            if (!before) continue;
            distance[i % n] = std::min(distance[i % n], i - *before);
            distance[*before % n] = std::min(distance[*before % n], i - *before);
        }
        std::vector<int> out;
        for (int q : queries) out.push_back(distance[q] == n ? -1 : distance[q]);
        return out;
    }
};
