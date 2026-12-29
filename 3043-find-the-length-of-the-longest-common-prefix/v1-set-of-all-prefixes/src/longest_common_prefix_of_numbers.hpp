#pragma once

#include <algorithm>
#include <string>
#include <vector>

#include "my_hash_set.hpp"

class LongestCommonPrefixOfNumbers {
public:
    int longestCommonPrefix(const std::vector<int>& arr1, const std::vector<int>& arr2) {
        MyHashSet<int> prefixes;
        for (int x : arr1)
            for (; x > 0; x /= 10) prefixes.insert(x);
        int longest = 0;
        for (int y : arr2) {
            while (y > longest && !prefixes.contains(y)) y /= 10;
            longest = std::max(longest, y > 0 && prefixes.contains(y) ? y : 0);
        }
        return longest == 0 ? 0 : static_cast<int>(std::to_string(longest).size());
    }
};
