#pragma once

#include <cctype>
#include <iterator>
#include <string>

class ValidWord {
public:
    bool isValid(const std::string& word) {
        if (std::ssize(word) < 3) return false;
        bool vowel = false, consonant = false;
        for (char c : word) {
            if (static_cast<int>(std::string("aeiouAEIOU").find(c)) >= 0) vowel = true;
            else if (std::isalpha(c)) consonant = true;
            else if (!std::isdigit(c)) return false;
        }
        return vowel && consonant;
    }
};
