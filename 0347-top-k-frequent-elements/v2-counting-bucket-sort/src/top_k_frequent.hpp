#pragma once

#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class TopKFrequent {
public:
    std::vector<int> topKFrequent(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> count;
        for (int x : nums) ++count[x];
        std::vector<std::vector<int>> bucket(nums.size() + 1);
        for (const auto& e : count) bucket[e.value].push_back(e.key);
        std::vector<int> out(k);
        int filled = 0;
        for (int f = std::ssize(nums); f > 0 && filled < k; --f) {
            for (int v : bucket[f]) {
                if (filled < k) out[filled++] = v;
            }
        }
        return out;
    }
};
