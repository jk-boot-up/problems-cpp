#pragma once

#include <cstddef>
#include <iterator>
#include <optional>
#include <random>
#include <vector>

#include "my_hash_map.hpp"

class RandomizedSet {
    std::vector<int> values;
    MyHashMap<int, int> indexOf;
    std::mt19937 random;

public:
    explicit RandomizedSet(std::mt19937 random = std::mt19937(std::random_device{}())) : random(random) {}

    bool insert(int val) {
        if (indexOf.contains(val)) {
            return false;
        }
        indexOf[val] = std::ssize(values);
        values.push_back(val);
        return true;
    }

    bool remove(int val) {
        std::optional<int> idx = indexOf.get(val);
        if (!idx.has_value()) {
            return false;
        }
        int last = values.back();
        values[*idx] = last;  // move the last value into the gap
        indexOf[last] = *idx;
        values.pop_back();
        indexOf.erase(val);
        return true;
    }

    int getRandom() { return values[std::uniform_int_distribution<std::size_t>(0, values.size() - 1)(random)]; }
};
