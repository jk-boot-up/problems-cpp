#pragma once

#include <iterator>
#include <sstream>
#include <string>
#include <vector>

class LengthOfLastWord {
public:
    int lengthOfLastWord(const std::string& s) {
        std::istringstream text(s);
        std::vector<std::string> words;
        for (std::string word; text >> word;) words.push_back(word);
        return std::ssize(words.back());
    }
};
