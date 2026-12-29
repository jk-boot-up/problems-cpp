#pragma once

#include <iterator>
#include <string>

class ReverseString {
public:
    void reverseString(std::string& s) {
        std::string copy = s;
        for (int i = 0; i < std::ssize(s); ++i) s[i] = copy[std::ssize(s) - 1 - i];
    }
};
