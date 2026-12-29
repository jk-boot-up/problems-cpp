#pragma once

#include <cctype>
#include <stack>
#include <string>

#include "container_utils.hpp"

class ReverseOnlyLetters {
public:
    std::string reverseOnlyLetters(const std::string& s) {
        std::stack<char> letters;
        for (char c : s)
            if (std::isalpha(c)) letters.push(c);
        std::string out;
        for (char c : s) out += std::isalpha(c) ? takeTop(letters) : c;
        return out;
    }
};
