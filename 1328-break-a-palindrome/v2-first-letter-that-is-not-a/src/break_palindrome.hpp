#pragma once

#include <iterator>
#include <string>

class BreakPalindrome {
public:
    std::string breakPalindrome(const std::string& palindrome) {
        std::string c = palindrome;
        if (std::ssize(c) == 1) return "";
        for (int i = 0; i < std::ssize(c) / 2; ++i) {
            if (c[i] == 'a') continue;
            c[i] = 'a';
            return c;
        }
        c.back() = 'b';
        return c;
    }
};
