#pragma once

#include <string>

#include "my_hash_set.hpp"

class LongestPalindrome {
public:
    int longestPalindrome(const std::string& s) {
        MyHashSet<char> open;
        int length = 0;
        for (char c : s) {
            if (open.insert(c)) continue;
            open.erase(c);
            length += 2;
        }
        return open.empty() ? length : length + 1;
    }
};
