#pragma once

#include <algorithm>
#include <string>
#include <vector>

#include "string_utils.hpp"

class ReverseWordsIII {
public:
    std::string reverseWords(const std::string& s) {
        std::vector<std::string> words = split(s, ' ');
        for (std::string& word : words) std::reverse(word.begin(), word.end());
        return join(words, " ");
    }
};
