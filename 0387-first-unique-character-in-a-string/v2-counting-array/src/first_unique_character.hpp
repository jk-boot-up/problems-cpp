#pragma once

#include <iterator>
#include <string>
#include <vector>

class FirstUniqueCharacter {
public:
    int firstUniqChar(const std::string& s) {
        std::vector<int> count(26);
        for (char c : s) ++count[c - 'a'];
        for (int i = 0; i < std::ssize(s); ++i) {
            if (count[s[i] - 'a'] == 1) return i;
        }
        return -1;
    }
};
