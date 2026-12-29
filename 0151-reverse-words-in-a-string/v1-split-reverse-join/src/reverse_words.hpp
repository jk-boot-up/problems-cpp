#pragma once

#include <algorithm>
#include <sstream>
#include <string>
#include <vector>

#include "string_utils.hpp"

class ReverseWords {
public:
    std::string reverseWords(const std::string& s) {
        std::istringstream in(s);  // >> skips any run of spaces
        std::vector<std::string> words;
        for (std::string word; in >> word;) words.push_back(word);
        std::reverse(words.begin(), words.end());
        return join(words, " ");
    }
};
