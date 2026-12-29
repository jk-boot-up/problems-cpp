#pragma once

#include <iterator>
#include <string>
#include <vector>

class WordsContaining {
public:
    std::vector<int> findWordsContaining(const std::vector<std::string>& words, char x) {
        std::vector<int> found;
        for (int i = 0; i < std::ssize(words); ++i)
            if (static_cast<int>(words[i].find(x)) >= 0) found.push_back(i);
        return found;
    }
};
