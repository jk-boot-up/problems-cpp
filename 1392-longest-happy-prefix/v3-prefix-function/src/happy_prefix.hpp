#pragma once

#include <iterator>
#include <string>
#include <vector>

class HappyPrefix {
public:
    std::string longestPrefix(const std::string& s) {
        std::vector<int> border(s.size());
        for (int i = 1, length = 0; i < std::ssize(s); ++i) {
            while (length > 0 && s[i] != s[length]) length = border[length - 1];
            if (s[i] == s[length]) ++length;
            border[i] = length;
        }
        return s.substr(0, border[std::ssize(s) - 1]);
    }
};
