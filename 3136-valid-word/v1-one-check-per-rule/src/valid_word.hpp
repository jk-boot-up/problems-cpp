#pragma once

#include <algorithm>
#include <cctype>
#include <string>

class ValidWord {
public:
    bool isValid(const std::string& word) {
        auto isLetterOrDigit = [](char c) { return std::isalnum(c) != 0; };
        auto isVowel = [](char c) { return std::string("aeiouAEIOU").find(c) != std::string::npos; };
        auto isConsonant = [&](char c) { return std::isalpha(c) && !isVowel(c); };
        return word.size() >= 3 && std::all_of(word.begin(), word.end(), isLetterOrDigit) &&
               std::any_of(word.begin(), word.end(), isVowel) && std::any_of(word.begin(), word.end(), isConsonant);
    }
};
