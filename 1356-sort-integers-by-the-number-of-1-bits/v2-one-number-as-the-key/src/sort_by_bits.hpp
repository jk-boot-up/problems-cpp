#pragma once

#include <algorithm>
#include <bit>
#include <iterator>
#include <vector>

class SortByBits {
public:
    std::vector<int> sortByBits(const std::vector<int>& arr) {
        std::vector<int> keys(arr.size());
        for (int i = 0; i < std::ssize(arr); ++i)
            keys[i] = std::popcount(static_cast<unsigned>(arr[i])) * 100000 + arr[i];
        std::sort(keys.begin(), keys.end());
        for (int i = 0; i < std::ssize(keys); ++i) keys[i] %= 100000;
        return keys;
    }
};
