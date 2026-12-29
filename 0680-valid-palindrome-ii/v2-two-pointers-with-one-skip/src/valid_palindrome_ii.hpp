#pragma once

#include <iterator>
#include <string>

class ValidPalindromeII {
public:
    bool validPalindrome(const std::string& s) {
        for (int l = 0, r = std::ssize(s) - 1; l < r; ++l, --r) {
            if (s[l] != s[r]) return isPalindrome(s, l + 1, r) || isPalindrome(s, l, r - 1);
        }
        return true;
    }

private:
    static bool isPalindrome(const std::string& s, int l, int r) {
        while (l < r) {
            if (s[l++] != s[r--]) return false;
        }
        return true;
    }
};
