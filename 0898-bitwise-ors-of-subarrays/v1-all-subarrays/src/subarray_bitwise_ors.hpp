#pragma once

#include <iterator>
#include <vector>

#include "my_hash_set.hpp"

class SubarrayBitwiseOrs {
public:
    int subarrayBitwiseORs(const std::vector<int>& arr) {
        MyHashSet<int> all;
        for (int i = 0; i < std::ssize(arr); ++i) {
            int or_ = 0;
            for (int j = i; j < std::ssize(arr); ++j) all.insert(or_ |= arr[j]);
        }
        return std::ssize(all);
    }
};
