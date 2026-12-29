#pragma once

#include <cstddef>
#include <iterator>
#include <random>
#include <vector>

#include "my_hash_map.hpp"
#include "my_hash_set.hpp"

class RandomizedCollection {
    std::vector<int> values;
    MyHashMap<int, MyHashSet<int>> positions;
    std::mt19937 random{std::random_device{}()};

public:
    bool insert(int val) {
        MyHashSet<int>& at = positions[val];
        at.insert(std::ssize(values));
        values.push_back(val);
        return at.size() == 1;
    }

    bool remove(int val) {
        MyHashSet<int>* at = positions.find(val);
        if (at == nullptr) return false;
        int hole = *at->begin(), end = std::ssize(values) - 1, last = values[end];
        at->erase(hole);
        if (hole != end) {
            values[hole] = last;
            positions.at(last).erase(end);
            positions.at(last).insert(hole);
        }
        values.pop_back();
        if (at->empty()) positions.erase(val);
        return true;
    }

    int getRandom() { return values[std::uniform_int_distribution<std::size_t>(0, values.size() - 1)(random)]; }
};
