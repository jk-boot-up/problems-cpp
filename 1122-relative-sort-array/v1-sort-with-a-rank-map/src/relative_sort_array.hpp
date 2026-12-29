#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_map.hpp"

class RelativeSortArray {
public:
    std::vector<int> relativeSortArray(const std::vector<int>& arr1, const std::vector<int>& arr2) {
        MyHashMap<int, int> rank;
        for (int i = 0; i < std::ssize(arr2); ++i) rank[arr2[i]] = i;
        const int last = std::ssize(arr2);  // the rank of every value that is not in arr2
        std::vector<int> out = arr1;
        std::sort(out.begin(), out.end(), [&](int a, int b) {
            int p = rank.getOrDefault(a, last), q = rank.getOrDefault(b, last);
            return p != q ? p < q : a < b;
        });
        return out;
    }
};
