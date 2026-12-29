#pragma once

#include <algorithm>
#include <cctype>
#include <string>

class ValidPalindrome {
public:
    bool isPalindrome(const std::string& s) {
        std::string clean;
        for (char c : s)
            if (std::isalnum(c)) clean += static_cast<char>(std::tolower(c));
        std::string text = clean;
        std::reverse(clean.begin(), clean.end());
        return text == clean;
    }
};
