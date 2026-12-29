#pragma once

#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class RestoreArrayFromPairs {
public:
    std::vector<int> restoreArray(const std::vector<std::vector<int>>& adjacentPairs) {
        MyHashMap<int, std::vector<int>> next;
        for (const std::vector<int>& p : adjacentPairs) {
            next[p[0]].push_back(p[1]);
            next[p[1]].push_back(p[0]);
        }
        std::vector<int> out(adjacentPairs.size() + 1);
        for (const auto& e : next) {
            if (e.value.size() == 1) out[0] = e.key;  // an end of the array has one neighbour
        }
        out[1] = next.at(out[0]).front();
        for (int i = 2; i < std::ssize(out); ++i) {
            const std::vector<int>& both = next.at(out[i - 1]);
            out[i] = both.front() == out[i - 2] ? both.back() : both.front();
        }
        return out;
    }
};
