#pragma once

#include <iterator>
#include <string>

class ValidPalindromeII {
public:
    bool validPalindrome(const std::string& s) {
        if (isPalindrome(s)) return true;
        for (int i = 0; i < std::ssize(s); ++i)
            if (isPalindrome(s.substr(0, i) + s.substr(i + 1))) return true;
        return false;
    }

private:
    bool isPalindrome(const std::string& text) { return std::string(text.rbegin(), text.rend()) == text; }
};
