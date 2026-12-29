#pragma once

#include <cctype>
#include <iterator>
#include <string>

class ValidPalindrome {
public:
    bool isPalindrome(const std::string& s) {
        int l = 0, r = std::ssize(s) - 1;
        while (l < r) {
            while (l < r && !std::isalnum(s[l])) ++l;
            while (l < r && !std::isalnum(s[r])) --r;
            if (static_cast<char>(std::tolower(s[l])) != static_cast<char>(std::tolower(s[r]))) {
                return false;
            }
            ++l;
            --r;
        }
        return true;
    }
};
