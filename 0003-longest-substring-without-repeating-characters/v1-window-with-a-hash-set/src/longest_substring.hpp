#pragma once

#include <algorithm>
#include <iterator>
#include <string>

#include "my_hash_set.hpp"

class LongestSubstring {
public:
    int lengthOfLongestSubstring(const std::string& s) {
        MyHashSet<char> window;
        int left = 0, best = 0;
        for (int right = 0; right < std::ssize(s); ++right) {
            char c = s[right];
            while (window.contains(c)) {
                window.erase(s[left++]);
            }
            window.insert(c);
            best = std::max(best, right - left + 1);
        }
        return best;
    }
};
