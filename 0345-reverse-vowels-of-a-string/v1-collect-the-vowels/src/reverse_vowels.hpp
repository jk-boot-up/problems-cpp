#pragma once

#include <stack>
#include <string>

#include "container_utils.hpp"

class ReverseVowels {
public:
    std::string reverseVowels(const std::string& s) {
        std::stack<char> vowels;
        for (char c : s)
            if (isVowel(c)) vowels.push(c);
        std::string out;
        for (char c : s) out += isVowel(c) ? takeTop(vowels) : c;
        return out;
    }

private:
    bool isVowel(char c) { return static_cast<int>(std::string("aeiouAEIOU").find(c)) >= 0; }
};
