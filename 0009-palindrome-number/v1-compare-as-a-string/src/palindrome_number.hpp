#pragma once

#include <iterator>
#include <string>

class PalindromeNumber {
public:
    bool isPalindrome(int x) {
        std::string s = std::to_string(x);
        for (int i = 0, j = std::ssize(s) - 1; i < j; ++i, --j) {
            if (s[i] != s[j]) return false;
        }
        return true;
    }
};
