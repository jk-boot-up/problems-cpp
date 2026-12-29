#pragma once

#include <algorithm>
#include <cstddef>
#include <random>
#include <vector>

class RandomizedCollection {
    std::vector<int> values;
    std::mt19937 random{std::random_device{}()};

public:
    bool insert(int val) {
        bool isNew = std::find(values.begin(), values.end(), val) == values.end();
        values.push_back(val);
        return isNew;
    }

    bool remove(int val) {
        auto at = std::find(values.begin(), values.end(), val);
        if (at == values.end()) return false;
        values.erase(at);
        return true;
    }

    int getRandom() { return values[std::uniform_int_distribution<std::size_t>(0, values.size() - 1)(random)]; }
};
