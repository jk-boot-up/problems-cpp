#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

#include "string_utils.hpp"

class WordPattern {
public:
    bool wordPattern(const std::string& pattern, const std::string& s) {
        std::vector<std::string> words = split(s, ' ');
        if (words.size() != pattern.size()) return false;
        for (int i = 0; i < std::ssize(words); ++i) {
            auto letter = std::find(pattern.begin(), pattern.end(), pattern[i]) - pattern.begin();
            auto word = std::find(words.begin(), words.end(), words[i]) - words.begin();
            if (letter != word) return false;
        }
        return true;
    }
};
