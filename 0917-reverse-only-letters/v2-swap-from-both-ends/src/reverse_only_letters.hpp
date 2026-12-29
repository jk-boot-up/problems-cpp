#pragma once

#include <cctype>
#include <iterator>
#include <string>

class ReverseOnlyLetters {
public:
    std::string reverseOnlyLetters(const std::string& s) {
        std::string a = s;
        for (int l = 0, r = std::ssize(a) - 1; l < r;) {
            if (!std::isalpha(a[l])) ++l;
            else if (!std::isalpha(a[r])) --r;
            else {
                char t = a[l];
                a[l++] = a[r];
                a[r--] = t;
            }
        }
        return a;
    }
};
