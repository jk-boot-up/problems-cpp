#pragma once

#include <iterator>
#include <vector>

#include "my_hash_set.hpp"

class ThreeDigitEven {
public:
    int totalNumbers(const std::vector<int>& digits) {
        MyHashSet<int> found;
        int n = std::ssize(digits);
        for (int a = 0; a < n; ++a) {
            for (int b = 0; b < n; ++b) {
                for (int c = 0; c < n; ++c) {
                    if (a == b || b == c || a == c || digits[a] == 0 || digits[c] % 2 == 1) continue;
                    found.insert(100 * digits[a] + 10 * digits[b] + digits[c]);
                }
            }
        }
        return std::ssize(found);
    }
};
