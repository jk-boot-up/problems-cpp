#pragma once

#include <algorithm>
#include <cstddef>
#include <random>
#include <vector>

class RandomizedSet {
    std::vector<int> values;
    std::mt19937 random;

public:
    explicit RandomizedSet(std::mt19937 random = std::mt19937(std::random_device{}())) : random(random) {}

    bool insert(int val) {
        if (std::find(values.begin(), values.end(), val) != values.end()) return false;
        values.push_back(val);
        return true;
    }

    bool remove(int val) {
        auto at = std::find(values.begin(), values.end(), val);
        if (at == values.end()) return false;
        values.erase(at);
        return true;
    }

    int getRandom() { return values[std::uniform_int_distribution<std::size_t>(0, values.size() - 1)(random)]; }
};
