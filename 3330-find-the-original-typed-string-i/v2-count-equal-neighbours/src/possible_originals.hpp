#pragma once

#include <iterator>
#include <string>

class PossibleOriginals {
public:
    int possibleStringCount(const std::string& word) {
        int count = 1;
        for (int i = 1; i < std::ssize(word); ++i)
            if (word[i] == word[i - 1]) ++count;
        return count;
    }
};
