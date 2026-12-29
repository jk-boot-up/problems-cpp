#pragma once

#include <iterator>
#include <string>
#include <utility>

class ReverseString {
public:
    void reverseString(std::string& s) {
        for (int l = 0, r = std::ssize(s) - 1; l < r; ++l, --r) {
            std::swap(s[l], s[r]);
        }
    }
};
