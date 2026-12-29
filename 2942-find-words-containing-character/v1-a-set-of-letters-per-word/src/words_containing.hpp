#pragma once

#include <iterator>
#include <string>
#include <vector>

class WordsContaining {
public:
    std::vector<int> findWordsContaining(const std::vector<std::string>& words, char x) {
        std::vector<int> found;
        for (int i = 0; i < std::ssize(words); ++i) {
            int letters = 0;
            for (char c : words[i]) letters |= 1 << (c - 'a');
            if (((letters >> (x - 'a')) & 1) == 1) found.push_back(i);
        }
        return found;
    }
};
