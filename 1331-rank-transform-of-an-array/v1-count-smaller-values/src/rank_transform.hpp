#pragma once

#include <iterator>
#include <vector>

#include "my_hash_set.hpp"

class RankTransform {
public:
    std::vector<int> arrayRankTransform(const std::vector<int>& arr) {
        std::vector<int> out(arr.size());
        for (int i = 0; i < std::ssize(arr); ++i) {
            MyHashSet<int> smaller;
            for (int x : arr)
                if (x < arr[i]) smaller.insert(x);
            out[i] = std::ssize(smaller) + 1;
        }
        return out;
    }
};
