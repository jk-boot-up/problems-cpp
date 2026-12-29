#pragma once

#include <iterator>
#include <utility>
#include <vector>

#include "my_hash_set.hpp"

class SubarrayBitwiseOrs {
public:
    int subarrayBitwiseORs(const std::vector<int>& arr) {
        MyHashSet<int> all;
        std::vector<int> ending = {};
        for (int x : arr) {
            std::vector<int> next = {x};
            for (int y : ending)
                if ((y | x) != next.back()) next.push_back(y | x);
            for (int y : next) all.insert(y);
            ending = std::move(next);
        }
        return std::ssize(all);
    }
};
