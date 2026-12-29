#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

#include "my_hash_set.hpp"

class LongestFibonacciSubsequence {
public:
    int lenLongestFibSubseq(const std::vector<int>& arr) {
        MyHashSet<int> values;
        for (int x : arr) values.insert(x);
        int best = 0;
        for (int i = 0; i < std::ssize(arr); ++i) {
            for (int j = i + 1; j < std::ssize(arr); ++j) {
                int a = arr[i], b = arr[j], length = 2;
                while (values.contains(a + b)) {
                    b += a;
                    a = b - a;
                    ++length;
                }
                if (length > 2) best = std::max(best, length);
            }
        }
        return best;
    }
};
