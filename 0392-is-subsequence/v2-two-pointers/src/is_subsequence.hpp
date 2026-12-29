#pragma once

#include <iterator>
#include <string>

class IsSubsequence {
public:
    bool isSubsequence(const std::string& s, const std::string& t) {
        int i = 0;
        for (int j = 0; j < std::ssize(t) && i < std::ssize(s); ++j) {
            if (s[i] == t[j]) {
                ++i;
            }
        }
        return i == std::ssize(s);
    }
};
